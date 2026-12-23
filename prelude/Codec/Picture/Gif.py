#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc11aa3ce

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Codec/Picture/Gif.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Picture.Gif: GIF files, which can be animations.

    frames = [(palette, 10, circle(n)) for n in range(20)]  # images of indices into the palette
    writeGifImages("circle.gif", LoopingForever(), frames)

(encodeGifAnimation, in Codec.Picture, picks the palettes.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)
from struct import pack  #11 (line in Coconut source)
from struct import unpack_from  #11 (line in Coconut source)

from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Codec.Picture.Bitmap import greyPalette  #15 (line in Coconut source)
from prelude.Codec.Picture.Internal import big_endian  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import decoding  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import ImageError  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import interleaved  #16 (line in Coconut source)
from prelude.Codec.Picture.Internal import take_bytes  #16 (line in Coconut source)
from prelude.Codec.Picture.LZW import lzw_decode  #17 (line in Coconut source)
from prelude.Codec.Picture.LZW import lzw_encode  #17 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #18 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #18 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourceGif  #18 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import IndexedImage  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import palettedToTrueColor  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import PalettedImage  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #19 (line in Coconut source)
from prelude.Codec.Picture.Types import TrueColorImage  #19 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #29 (line in Coconut source)

#: type GifDelay = Int
#: -- in hundredths of a second
if TYPE_CHECKING:  #33 (line in Coconut source)
    GifDelay = _coconut.TypeAliasType("GifDelay", 'int')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    GifDelay = _coconut_type_alias('GifDelay', 'int', _coconut.globals())  #33 (line in Coconut source)



class _coconut_union_GifDisposalMethod(_coconut.union_base):  #36 (line in Coconut source)
    """
    data GifDisposalMethod
    -- what happens to a frame before the next one is drawn
    """  #40 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DisposalAny], _coconut.typing.Type[DisposalDoNot], _coconut.typing.Type[DisposalRestoreBackground], _coconut.typing.Type[DisposalRestorePrevious], _coconut.typing.Type[DisposalUnknown]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GifDisposalMethod]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('DisposalAny', 'DisposalDoNot', 'DisposalRestoreBackground', 'DisposalRestorePrevious', 'DisposalUnknown')  #36 (line in Coconut source)
_coconut.class_named(_coconut_py_str('GifDisposalMethod'))(_coconut_union_GifDisposalMethod)  #36 (line in Coconut source)
class DisposalAny(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalAny", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class DisposalDoNot(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalDoNot", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class DisposalRestoreBackground(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalRestoreBackground", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class DisposalRestorePrevious(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalRestorePrevious", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class DisposalUnknown(_coconut_union_GifDisposalMethod, _coconut.typing.NamedTuple("DisposalUnknown", [("code", 'int')]), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('code',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        code: int  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #45 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    GifDisposalMethod = DisposalAny | DisposalDoNot | DisposalRestoreBackground | DisposalRestorePrevious | DisposalUnknown  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_GifDisposalMethod.__union_variants__ = (DisposalAny, DisposalDoNot, DisposalRestoreBackground, DisposalRestorePrevious, DisposalUnknown)  #36 (line in Coconut source)
    _coconut_union_GifDisposalMethod.__union__ = _coconut_union_GifDisposalMethod  #36 (line in Coconut source)
    GifDisposalMethod = _coconut_union_GifDisposalMethod  #36 (line in Coconut source)

class _coconut_union_GifLooping(_coconut.union_base):  #48 (line in Coconut source)
    """
    data GifLooping
    """  #51 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LoopingNever], _coconut.typing.Type[LoopingForever], _coconut.typing.Type[LoopingRepeat]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GifLooping]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('LoopingNever', 'LoopingForever', 'LoopingRepeat')  #48 (line in Coconut source)
_coconut.class_named(_coconut_py_str('GifLooping'))(_coconut_union_GifLooping)  #48 (line in Coconut source)
class LoopingNever(_coconut_union_GifLooping, _coconut.collections.namedtuple("LoopingNever", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class LoopingForever(_coconut_union_GifLooping, _coconut.collections.namedtuple("LoopingForever", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class LoopingRepeat(_coconut_union_GifLooping, _coconut.typing.NamedTuple("LoopingRepeat", [("times", 'int')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('times',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        times: int  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (times,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('times',))  #54 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    GifLooping = LoopingNever | LoopingForever | LoopingRepeat  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_GifLooping.__union_variants__ = (LoopingNever, LoopingForever, LoopingRepeat)  #48 (line in Coconut source)
    _coconut_union_GifLooping.__union__ = _coconut_union_GifLooping  #48 (line in Coconut source)
    GifLooping = _coconut_union_GifLooping  #48 (line in Coconut source)

class GifFrame(_coconut.typing.NamedTuple("GifFrame", [("gfXOffset", 'int'), ("gfYOffset", 'int'), ("gfPalette", 'Maybe[Image[PixelRGB8]]'), ("gfTransparent", 'Maybe[int]'), ("gfDelay", 'int'), ("gfDisposal", 'GifDisposalMethod'), ("gfPixels", 'Image[Pixel8]')])):  #57 (line in Coconut source)
    """
    data GifFrame
    -- the palette can be left out if the whole file has one, and
    --  gfTransparent is the index of a color that isn't drawn
    """  #70 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('gfXOffset', 'gfYOffset', 'gfPalette', 'gfTransparent', 'gfDelay', 'gfDisposal', 'gfPixels')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        gfXOffset: int  #57 (line in Coconut source)
        gfYOffset: int  #57 (line in Coconut source)
        gfPalette: Maybe[Image[PixelRGB8]]  #57 (line in Coconut source)
        gfTransparent: Maybe[int]  #57 (line in Coconut source)
        gfDelay: int  #57 (line in Coconut source)
        gfDisposal: GifDisposalMethod  #57 (line in Coconut source)
        gfPixels: Image[Pixel8]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gfXOffset, gfYOffset, gfPalette, gfTransparent, gfDelay, gfDisposal, gfPixels,) = _coconut.data_field_getters(7)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gfXOffset', 'gfYOffset', 'gfPalette', 'gfTransparent', 'gfDelay', 'gfDisposal', 'gfPixels'))  #57 (line in Coconut source)

class GifEncode(_coconut.typing.NamedTuple("GifEncode", [("geWidth", 'int'), ("geHeight", 'int'), ("gePalette", 'Maybe[Image[PixelRGB8]]'), ("geBackground", 'Maybe[int]'), ("geLooping", 'GifLooping'), ("geFrames", '_coconut.typing.Sequence[GifFrame]')])):  #73 (line in Coconut source)
    """
    data GifEncode
    -- everything that a GIF file can have, for encodeComplexGifImage
    """  #84 (line in Coconut source)


# Reading:


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('geWidth', 'geHeight', 'gePalette', 'geBackground', 'geLooping', 'geFrames')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        geWidth: int  #73 (line in Coconut source)
        geHeight: int  #73 (line in Coconut source)
        gePalette: Maybe[Image[PixelRGB8]]  #73 (line in Coconut source)
        geBackground: Maybe[int]  #73 (line in Coconut source)
        geLooping: GifLooping  #73 (line in Coconut source)
        geFrames: _coconut.typing.Sequence[GifFrame]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (geWidth, geHeight, gePalette, geBackground, geLooping, geFrames,) = _coconut.data_field_getters(6)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('geWidth', 'geHeight', 'gePalette', 'geBackground', 'geLooping', 'geFrames'))  #73 (line in Coconut source)

class _Control(_coconut.typing.NamedTuple("_Control", [("disposal", 'int'), ("transparent", '_coconut.typing.Optional[int]'), ("delay", 'int')])):  #90 (line in Coconut source)
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('disposal', 'transparent', 'delay')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        disposal: int  #90 (line in Coconut source)
        transparent: _coconut.typing.Optional[int]  #90 (line in Coconut source)
        delay: int  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (disposal, transparent, delay,) = _coconut.data_field_getters(3)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    def __new__(cls, disposal: int=0, transparent: _coconut.typing.Optional[int]=None, delay: int=0):  #90 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (disposal, transparent, delay))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #90 (line in Coconut source)
        _field_defaults = {"disposal": __new__.__defaults__[0], "transparent": __new__.__defaults__[1], "delay": __new__.__defaults__[2]}  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('disposal', 'transparent', 'delay'))  #90 (line in Coconut source)


class _Frame(_coconut.typing.NamedTuple("_Frame", [("control", '_Control'), ("left", 'int'), ("top", 'int'), ("width", 'int'), ("height", 'int'), ("palette", '_coconut.typing.Optional[bytes]'), ("indices", 'bytes')])):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('control', 'left', 'top', 'width', 'height', 'palette', 'indices')  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        control: _Control  #93 (line in Coconut source)
        left: int  #93 (line in Coconut source)
        top: int  #93 (line in Coconut source)
        width: int  #93 (line in Coconut source)
        height: int  #93 (line in Coconut source)
        palette: _coconut.typing.Optional[bytes]  #93 (line in Coconut source)
        indices: bytes  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control, left, top, width, height, palette, indices,) = _coconut.data_field_getters(7)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control', 'left', 'top', 'width', 'height', 'palette', 'indices'))  #93 (line in Coconut source)


class _Gif(_coconut.typing.NamedTuple("_Gif", [("width", 'int'), ("height", 'int'), ("palette", '_coconut.typing.Optional[bytes]'), ("background", 'int'), ("frames", '_coconut.typing.Sequence[_Frame]')])):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('width', 'height', 'palette', 'background', 'frames')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        width: int  #96 (line in Coconut source)
        height: int  #96 (line in Coconut source)
        palette: _coconut.typing.Optional[bytes]  #96 (line in Coconut source)
        background: int  #96 (line in Coconut source)
        frames: _coconut.typing.Sequence[_Frame]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height, palette, background, frames,) = _coconut.data_field_getters(5)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height', 'palette', 'background', 'frames'))  #96 (line in Coconut source)


def _sub_blocks(contents: bytes, at: int) -> (_coconut.typing.Tuple[bytes, int]):  #99 (line in Coconut source)
    """The contents of blocks that each start with their sizes, and where they end."""  #100 (line in Coconut source)

    def next_block(start: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), _coconut.typing.Optional[int]])]:  #102 (line in Coconut source)
        if start is None:  #103 (line in Coconut source)
            return None  #104 (line in Coconut source)
        size = take_bytes(contents, start, 1)[0]  #105 (line in Coconut source)
        return ((start, size), start + 1 + size if size else None)  #106 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_block, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #102 (line in Coconut source)


    blocks = list(unfold(next_block, at))  #108 (line in Coconut source)
    return (b"".join((contents[start + 1:start + 1 + size] for start, size in blocks)), blocks[-1][0] + 1)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub_blocks)  #99 (line in Coconut source)


def _colors(contents: bytes, at: int, flags: int) -> (_coconut.typing.Tuple[_coconut.typing.Optional[bytes], int]):  #112 (line in Coconut source)
    """A palette, if the flags say that there is one, and where it ends."""  #113 (line in Coconut source)
    size = 3 << (flags & 7) + 1  #114 (line in Coconut source)
    return (take_bytes(contents, at, size), at + size) if flags & 128 else (None, at)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colors)  #112 (line in Coconut source)


def _read(contents: bytes) -> _Gif:  #118 (line in Coconut source)
    if contents[:6] not in (b"GIF87a", b"GIF89a"):  #119 (line in Coconut source)
        raise ImageError(f"Invalid Gif signature : {contents[:6].decode('latin-1')}")  #120 (line in Coconut source)
    width, height, flags, background = unpack_from("<HHBB", contents, 6)  #121 (line in Coconut source)
    palette, start = _colors(contents, 13, flags)  #122 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #124 (line in Coconut source)
    def next_frames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #124 (line in Coconut source)
        """The frames in a block, and what goes on after it."""  #125 (line in Coconut source)
        _coconut_match_check_0 = False  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #124 (line in Coconut source)
            _coconut_match_set_name_control = _coconut_sentinel  #124 (line in Coconut source)
            at = _coconut_sentinel  #124 (line in Coconut source)
            control = _coconut_sentinel  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if _coconut_match_args_len == 1:  #124 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #124 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #124 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_0[0]  #124 (line in Coconut source)
                _coconut_match_set_name_control = _coconut_match_temp_0[1]  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
        if _coconut_match_check_0:  #124 (line in Coconut source)
            at = _coconut_match_set_name_at  #124 (line in Coconut source)
            control = _coconut_match_set_name_control  #124 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #124 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_frames((at, control)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
        if _coconut_match_check_0 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_frames((at, control)):', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)


        _coconut_case_match_to_0 = tuple(contents[at:at + 2])  #126 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #127 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0x21) and (_coconut_case_match_to_0[1] == 0xF9):  #127 (line in Coconut source)
            _coconut_case_match_check_0 = True  #127 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #127 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0x21, 0xF9):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
            inside, after = _sub_blocks(contents, at + 2)  #128 (line in Coconut source)
            bits, delay, index = unpack_from("<BHB", inside)  #129 (line in Coconut source)
            return ([], (after, _Control(bits >> 2 & 7, index if bits & 1 else None, delay)))  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if not TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #131 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #131 (line in Coconut source)
                if TYPE_CHECKING:  #131 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0x21):  #131 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #131 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0x21, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                return ([], (_sub_blocks(contents, at + 2)[1], control))  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #133 (line in Coconut source)
                if TYPE_CHECKING:  #133 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0x2C):  #133 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #133 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0x2C, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
                frame, end = _frame(contents, at + 1, control)  #134 (line in Coconut source)
                return ([frame,], (end, _Control()))  #135 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #136 (line in Coconut source)
            _coconut_case_match_check_0 = True  #136 (line in Coconut source)
            _coconut_match_temp_1 = False  #136 (line in Coconut source)
            _coconut_match_temp_2 = False  #136 (line in Coconut source)
            _coconut_match_temp_3 = False  #136 (line in Coconut source)
            _coconut_match_temp_4 = False  #136 (line in Coconut source)
            if _coconut_case_match_check_0:  #136 (line in Coconut source)
                _coconut_case_match_check_0 = False  #136 (line in Coconut source)
                if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #136 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #136 (line in Coconut source)
                        _coconut_match_temp_1 = True  #136 (line in Coconut source)

                if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #136 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.list(_coconut_case_match_to_0)  #136 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_5) >= 1) and (_coconut_match_temp_5[0] == 0x3B):  #136 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #136 (line in Coconut source)
                        _coconut_match_temp_2 = True  #136 (line in Coconut source)

                if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == 0):  #136 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #136 (line in Coconut source)
                        _coconut_match_temp_3 = True  #136 (line in Coconut source)

                if not _coconut_case_match_check_0:  #136 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0) and (_coconut_case_match_to_0[1] == 0x3B):  #136 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #136 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #136 (line in Coconut source)
                        _coconut_match_temp_4 = True  #136 (line in Coconut source)


            if _coconut_case_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_1 or _coconut_match_temp_2 or _coconut_match_temp_3 or _coconut_match_temp_4):  #136 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case () or (0x3B, *_) or (0,) or (0, 0x3B):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
                return None  #137 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_sentinel  #138 (line in Coconut source)
                kind = _coconut_sentinel  #138 (line in Coconut source)
            if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #138 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.list(_coconut_case_match_to_0)  #138 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_6) >= 1:  #138 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_6[0]  #138 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_case_match_check_0:  #138 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #138 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #138 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (kind, *_):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #138 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
                raise ImageError(f"Unrecognized gif block {kind} @{at}")  #139 (line in Coconut source)

    if TYPE_CHECKING:  #124 (line in Coconut source)
        @_coconut_match_signature(next_frames)  # type: ignore  #124 (line in Coconut source)
        def next_frames(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #124 (line in Coconut source)


    return _Gif(width, height, palette, background, list(flatten(unfold(next_frames, (start, _Control())))))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #118 (line in Coconut source)


def _frame(contents: bytes, at: int, control: _Control) -> (_coconut.typing.Tuple[_Frame, int]):  #144 (line in Coconut source)
    left, top, width, height, flags = unpack_from("<HHHHB", contents, at)  #145 (line in Coconut source)
    palette, start = _colors(contents, at + 9, flags)  #146 (line in Coconut source)
    squeezed, after = _sub_blocks(contents, start + 1)  #147 (line in Coconut source)
    key_size = contents[start]  #148 (line in Coconut source)
    if key_size > 11:  #149 (line in Coconut source)
        raise ImageError("Invalid size of codes")  #150 (line in Coconut source)
    plain = lzw_decode(squeezed, key_size, width * height).ljust(width * height, b"\0")  #151 (line in Coconut source)
    indices = _in_order(plain, width, height) if flags & 64 else plain  #152 (line in Coconut source)
    return (_Frame(control, left, top, width, height, palette, indices), after)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame)  #144 (line in Coconut source)


def _in_order(contents: bytes, width: int, height: int) -> bytes:  #156 (line in Coconut source)
    """The rows of an interlaced image: every eighth, then those between them, and so on."""  #157 (line in Coconut source)
    stored = [y for start, step in ((0, 8), (4, 8), (2, 4), (1, 2)) for y in range(start, height, step)]  #158 (line in Coconut source)
    rows = sorted(enumerate(stored), key=_coconut.operator.itemgetter((1)))  #159 (line in Coconut source)
    return b"".join((contents[i * width:(i + 1) * width] for i, _ in rows))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _images(gif: _Gif) -> _coconut.typing.Iterable[PalettedImage]:  #163 (line in Coconut source)
    """What's on the screen after each frame. (Only an image that's alone on the screen keeps its palette.)"""  #164 (line in Coconut source)
    if not gif.frames:  #165 (line in Coconut source)
        return []  #166 (line in Coconut source)
    first = gif.frames[0]  #167 (line in Coconut source)
    clear = first.control.transparent is not None  #168 (line in Coconut source)
    pixel_type, each = (PixelRGBA8, 4) if clear else (PixelRGB8, 3)  #169 (line in Coconut source)
    shared = gif.palette or greyPalette.imageData  #170 (line in Coconut source)
    behind = gif.palette[gif.background * 3:gif.background * 3 + 3] if gif.palette else b""  #171 (line in Coconut source)
    background = bytes(4) if clear else behind.ljust(3, b"\0")  #172 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0, frame')  #174 (line in Coconut source)
    def draw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #174 (line in Coconut source)
        """What the next frame is drawn over, and what this one shows, as rows of pixels."""  #175 (line in Coconut source)
        _coconut_match_check_1 = False  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_match_set_name_under = _coconut_sentinel  #174 (line in Coconut source)
            _coconut_match_set_name_frame = _coconut_sentinel  #174 (line in Coconut source)
            under = _coconut_sentinel  #174 (line in Coconut source)
            frame = _coconut_sentinel  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("frame" in _coconut_match_kwargs)):  #174 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #174 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("frame")  #174 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #174 (line in Coconut source)
                _coconut_match_set_name_under = _coconut_match_temp_7[0]  #174 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_match_temp_8  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_1 = True  #174 (line in Coconut source)
        if _coconut_match_check_1:  #174 (line in Coconut source)
            under = _coconut_match_set_name_under  #174 (line in Coconut source)
            frame = _coconut_match_set_name_frame  #174 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #174 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def draw((under, _), frame):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
        if _coconut_match_check_1 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('def draw((under, _), frame):', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)


        painted, kept = _painted(frame, frame.palette or shared, each)  #176 (line in Coconut source)
        start, size = frame.left * each, frame.width * each  #177 (line in Coconut source)

        def drawn(y: int, row: bytes) -> bytes:  #179 (line in Coconut source)
            at = (y - frame.top) * size  #180 (line in Coconut source)
            old = row[start:start + size]  #181 (line in Coconut source)
            line = painted[at:at + len(old)]  #182 (line in Coconut source)
            return row[:start] + (_over(old, line, kept[at:at + len(old)]) if kept else line) + row[start + size:]  #183 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #179 (line in Coconut source)


        def cleared(row: bytes) -> bytes:  #185 (line in Coconut source)
            return row[:start] + (background * frame.width)[:len(row) - start] + row[start + size:]  #186 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(cleared, None, lambda: {"bytes": lambda: bytes})  #185 (line in Coconut source)


        inside = range(frame.top, frame.top + frame.height)  #188 (line in Coconut source)
        shown = [drawn(y, row) if y in inside else row for y, row in enumerate(under)]  #189 (line in Coconut source)
        _coconut_case_match_to_1 = frame.control.disposal  #190 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #191 (line in Coconut source)
        if _coconut_case_match_to_1 == 2:  #191 (line in Coconut source)
            _coconut_case_match_check_1 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #191 (line in Coconut source)
            return ([cleared(row) if y in inside else row for y, row in enumerate(shown)], shown)  #192 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #193 (line in Coconut source)
            if _coconut_case_match_to_1 == 3:  #193 (line in Coconut source)
                _coconut_case_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #193 (line in Coconut source)
                return (under, shown)  #194 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #195 (line in Coconut source)
            return (shown, shown)  #196 (line in Coconut source)

    if TYPE_CHECKING:  #174 (line in Coconut source)
        @_coconut_match_signature(draw)  # type: ignore  #174 (line in Coconut source)
        def draw(_coconut_match_arg_0: _coconut.typing.Any, /, frame: _coconut.typing.Any): ...  #174 (line in Coconut source)


    def screens(start: T.List[bytes], frames: _coconut.typing.Sequence[_Frame]) -> _coconut.typing.Iterable[PalettedImage]:  #198 (line in Coconut source)
        return (TrueColorImage(Image(gif.width, gif.height, b"".join(shown), pixel_type))  #199 (line in Coconut source)
            for _, shown in _coconut_iter_getitem(scan(draw, frames, (start, start)), _coconut.slice(1, None)))  #200 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(screens, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "_coconut": lambda: _coconut, "_Frame": lambda: _Frame, "PalettedImage": lambda: PalettedImage})  #198 (line in Coconut source)


    if clear or (first.left, first.top, first.width, first.height) != (0, 0, gif.width, gif.height):  #203 (line in Coconut source)
        return _coconut_tail_call_of(screens)([background * gif.width,] * gif.height, gif.frames)  #204 (line in Coconut source)
    colors = first.palette or shared  #205 (line in Coconut source)
    indexed = IndexedImage(  #206 (line in Coconut source)
        Image(gif.width, gif.height, first.indices, Pixel8), Image(len(colors) // 3, 1, colors, PixelRGB8))  #207 (line in Coconut source)
    if len(gif.frames) == 1:  #209 (line in Coconut source)
        return [indexed,]  #210 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [indexed,], lambda: _coconut_iter_getitem(screens([background * gif.width,] * gif.height, gif.frames), _coconut.slice(1, None)))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_images)  #163 (line in Coconut source)


def _painted(frame: _Frame, palette: bytes, each: int) -> (_coconut.typing.Tuple[bytes, bytes]):  #214 (line in Coconut source)
    """A frame's pixels, and which of their bits are to come from what's under them (or nothing, if none are)."""  #215 (line in Coconut source)
    transparent = frame.control.transparent  #216 (line in Coconut source)
# (indices outside of the palette are its first color)
    tables = [  #218 (line in Coconut source)
        (plane + plane[:1] * 256)[:256] for plane in (palette[0::3], palette[1::3], palette[2::3], b"\xff")[:each]]  #219 (line in Coconut source)
    seen = lambda table: table if transparent is None else table[:transparent] + b"\0" + table[transparent + 1:]  #221 (line in Coconut source)
    painted = interleaved((frame.indices.translate(seen(table)) for table in tables))  #222 (line in Coconut source)
    if transparent is None or transparent not in frame.indices:  #223 (line in Coconut source)
        return (painted, b"")  #224 (line in Coconut source)
    hidden = frame.indices.translate(bytes(transparent) + b"\xff" + bytes(255 - transparent))  #225 (line in Coconut source)
    return (painted, interleaved([hidden,] * each))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_painted)  #214 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _over(old: bytes, line: bytes, kept: bytes) -> bytes:  #229 (line in Coconut source)
    """A row over another, some of whose bits are kept."""  #230 (line in Coconut source)
    return _coconut_tail_call_of((big_endian(old) & big_endian(kept) | big_endian(line)).to_bytes)(len(old), "big")  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #229 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #234 (line in Coconut source)
    gif = _read(contents)  #235 (line in Coconut source)
    if not gif.frames:  #236 (line in Coconut source)
        raise ImageError("No image in gif file")  #237 (line in Coconut source)
    return (_coconut_iter_getitem(_images(gif._replace(frames=gif.frames[:1])), 0), basicMetadata(SourceGif(), gif.width, gif.height))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def decodeGif(contents: bytes) -> Either[str, Image[T.Any]]:  #241 (line in Coconut source)
    """
    decodeGif :: ByteString -> Either String DynamicImage
    -- the first image
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(decodeGifWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGif)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def decodeGifWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #249 (line in Coconut source)
    """
    decodeGifWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(decodeGifWithPaletteAndMetadata(contents).__fmap__)(lambda found: (palettedToTrueColor(found[0]), found[1]))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGifWithMetadata)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def decodeGifWithPaletteAndMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #256 (line in Coconut source)
    """
    decodeGifWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGifWithPaletteAndMetadata)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def decodeGifImages(contents: bytes) -> Either[str, T.List[Image[T.Any]]]:  #263 (line in Coconut source)
    """
    decodeGifImages :: ByteString -> Either String [DynamicImage]
    -- everything that an animation shows
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_coconut_base_compose(_read, (_images, 0, False), (_coconut_builtin_partial(map, palettedToTrueColor), 0, False), (list, 0, False)), contents)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGifImages)  #263 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def getDelaysGifImages(contents: bytes) -> Either[str, T.List[GifDelay]]:  #271 (line in Coconut source)
    """
    getDelaysGifImages :: ByteString -> Either String [GifDelay]
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(lambda contents: [frame.control.delay for frame in _read(contents).frames], contents)  #275 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDelaysGifImages)  #271 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    def _checked(spec: GifEncode) -> _coconut.typing.Optional[str]:  #281 (line in Coconut source)
        """What's wrong with what's to be written, if anything is."""  #281 (line in Coconut source)

        if _coconut.isinstance(spec, GifEncode):  #284 (line in Coconut source)
            width = spec.geWidth  #284 (line in Coconut source)
            height = spec.geHeight  #284 (line in Coconut source)
            shared = spec.gePalette  #284 (line in Coconut source)
            background = spec.geBackground  #284 (line in Coconut source)
            frames = spec.geFrames  #284 (line in Coconut source)
            _coconut_where_numbers_0 = lambda wrong: [i for i, frame in enumerate(frames) if wrong(frame)]  #285 (line in Coconut source)
            _coconut_where_sized_0 = lambda n: 0 < n <= 0xFFFF  #286 (line in Coconut source)
            _coconut_where_length_0 = lambda palette: palette.x.imageWidth if (isinstance)(palette, Just) else 0  #287 (line in Coconut source)
            _coconut_where_valid_0 = lambda palette: (isinstance)(palette, Nothing) or (  #288 (line in Coconut source)
                palette.x.imageHeight == 1 and 0 < palette.x.imageWidth <= 256)  #289 (line in Coconut source)
            _coconut_where_size_of_0 = lambda palette: _coconut_where_length_0(palette) or _coconut_where_length_0(shared)  #291 (line in Coconut source)
            _coconut_where_checks_0 = [  #292 (line in Coconut source)
                (not frames, "No GIF frames"),  #293 (line in Coconut source)
                (not (_coconut_where_sized_0(width) and _coconut_where_sized_0(height)), "Invalid screen bounds"), (  #294 (line in Coconut source)
                    _coconut_where_numbers_0(lambda f: not (_coconut_where_sized_0(f.gfPixels.imageWidth) and _coconut_where_sized_0(f.gfPixels.imageHeight))),  #296 (line in Coconut source)
                    "GIF frames with invalid bounds: "),  #297 (line in Coconut source)
                    (_coconut_where_numbers_0(lambda f: not (  #300 (line in Coconut source)
                        0 <= f.gfXOffset <= width - f.gfPixels.imageWidth  #301 (line in Coconut source)
                        and 0 <= f.gfYOffset <= height - f.gfPixels.imageHeight)),  #302 (line in Coconut source)
                    "GIF frames out of screen bounds: "),  #304 (line in Coconut source)
                (not _coconut_where_valid_0(shared), "Invalid global palette size"),  #306 (line in Coconut source)
                (_coconut_where_numbers_0(lambda f: not _coconut_where_valid_0(f.gfPalette)), "Invalid palette size in GIF frames: "), (  #307 (line in Coconut source)
                    (isinstance)(background, Just) and not background.x < _coconut_where_size_of_0(shared),  #309 (line in Coconut source)
                    "GIF background index absent from global palette"),  #310 (line in Coconut source)
                    (_coconut_where_numbers_0(lambda f: (isinstance)(f.gfTransparent, Just) and not f.gfTransparent.x < _coconut_where_size_of_0(f.gfPalette)),  #313 (line in Coconut source)
                    "GIF transparent index absent from palettes for frames: "),  #314 (line in Coconut source)
                    (_coconut_where_numbers_0(lambda f: max(f.gfPixels.imageData) >= _coconut_where_size_of_0(f.gfPalette)),  #317 (line in Coconut source)
                    "GIF image frames with color indexes missing from palette: ")]  #318 (line in Coconut source)
            _coconut_where_problems_0 = (said + (str(wrong) if (isinstance)(wrong, list) else "") for wrong, said in _coconut_where_checks_0 if wrong)  #321 (line in Coconut source)


            return next(_coconut_where_problems_0, None)  #284 (line in Coconut source)

        raise _coconut.NotImplementedError  #281 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(spec: GifEncode) -> None:  #281 (line in Coconut source)
        if _coconut.isinstance(spec, GifEncode):  #281 (line in Coconut source)
            pass  #281 (line in Coconut source)
        else:  #281 (line in Coconut source)
            _coconut.match_must_be_total(spec)  #281 (line in Coconut source)

else:  #281 (line in Coconut source)
    @_coconut_match_params('1 spec', {"spec": 'GifEncode', "return": '_coconut.typing.Optional[str]'})  #281 (line in Coconut source)
    def _checked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """What's wrong with what's to be written, if anything is."""  #281 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_2:  #284 (line in Coconut source)
            if _coconut_match_args_len == 1:  #284 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, GifEncode):  #284 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is GifEncode and _coconut.len(_coconut_match_temp_9) == 6 else _coconut_match_data_fields(_coconut_match_temp_9, GifEncode, 'GifEncode', 6)  #284 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #284 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_10[0]  #284 (line in Coconut source)
                        _coconut_match_set_name_height = _coconut_match_temp_10[1]  #284 (line in Coconut source)
                        _coconut_match_set_name_shared = _coconut_match_temp_10[2]  #284 (line in Coconut source)
                        _coconut_match_set_name_background = _coconut_match_temp_10[3]  #284 (line in Coconut source)
                        _coconut_match_set_name_frames = _coconut_match_temp_10[5]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_2 = True  #284 (line in Coconut source)
            if _coconut_match_check_2:  #284 (line in Coconut source)
                width = _coconut_match_set_name_width  #284 (line in Coconut source)
                height = _coconut_match_set_name_height  #284 (line in Coconut source)
                shared = _coconut_match_set_name_shared  #284 (line in Coconut source)
                background = _coconut_match_set_name_background  #284 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #284 (line in Coconut source)

                _coconut_where_numbers_0 = lambda wrong: [i for i, frame in enumerate(frames) if wrong(frame)]  #285 (line in Coconut source)
                _coconut_where_sized_0 = lambda n: 0 < n <= 0xFFFF  #286 (line in Coconut source)
                _coconut_where_length_0 = lambda palette: palette.x.imageWidth if (isinstance)(palette, Just) else 0  #287 (line in Coconut source)
                _coconut_where_valid_0 = lambda palette: (isinstance)(palette, Nothing) or (  #288 (line in Coconut source)
                    palette.x.imageHeight == 1 and 0 < palette.x.imageWidth <= 256)  #289 (line in Coconut source)
                _coconut_where_size_of_0 = lambda palette: _coconut_where_length_0(palette) or _coconut_where_length_0(shared)  #291 (line in Coconut source)
                _coconut_where_checks_0 = [(not frames, "No GIF frames"),  #293 (line in Coconut source)
                    (not (_coconut_where_sized_0(width) and _coconut_where_sized_0(height)), "Invalid screen bounds"), (  #294 (line in Coconut source)
                        _coconut_where_numbers_0(lambda f: not (_coconut_where_sized_0(f.gfPixels.imageWidth) and _coconut_where_sized_0(f.gfPixels.imageHeight))),  #296 (line in Coconut source)
                        "GIF frames with invalid bounds: "),  #297 (line in Coconut source)
                        (_coconut_where_numbers_0(lambda f: not (  #300 (line in Coconut source)
                            0 <= f.gfXOffset <= width - f.gfPixels.imageWidth  #301 (line in Coconut source)
                            and 0 <= f.gfYOffset <= height - f.gfPixels.imageHeight)),  #302 (line in Coconut source)
                        "GIF frames out of screen bounds: "),  #304 (line in Coconut source)
                    (not _coconut_where_valid_0(shared), "Invalid global palette size"),  #306 (line in Coconut source)
                    (_coconut_where_numbers_0(lambda f: not _coconut_where_valid_0(f.gfPalette)), "Invalid palette size in GIF frames: "), (  #307 (line in Coconut source)
                        (isinstance)(background, Just) and not background.x < _coconut_where_size_of_0(shared),  #309 (line in Coconut source)
                        "GIF background index absent from global palette"),  #310 (line in Coconut source)
                        (_coconut_where_numbers_0(lambda f: (isinstance)(f.gfTransparent, Just) and not f.gfTransparent.x < _coconut_where_size_of_0(f.gfPalette)),  #313 (line in Coconut source)
                        "GIF transparent index absent from palettes for frames: "),  #314 (line in Coconut source)
                        (_coconut_where_numbers_0(lambda f: max(f.gfPixels.imageData) >= _coconut_where_size_of_0(f.gfPalette)),  #317 (line in Coconut source)
                        "GIF image frames with color indexes missing from palette: ")]  #318 (line in Coconut source)
                _coconut_where_problems_0 = (said + (str(wrong) if (isinstance)(wrong, list) else "") for wrong, said in _coconut_where_checks_0 if wrong)  #321 (line in Coconut source)


                return next(_coconut_where_problems_0, None)  #284 (line in Coconut source)


        if _coconut_match_check_2 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked:', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




def _table_bits(palette: Image[T.Any]) -> int:  #285 (line in Coconut source)
    return max(1, (palette.imageWidth - 1).bit_length())  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_bits)  #324 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _table(palette: Image[T.Any]) -> bytes:  #327 (line in Coconut source)
    return _coconut_tail_call_of(palette.imageData.ljust)(3 << _table_bits(palette), b"\0")  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #327 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def _looping(looping: GifLooping) -> bytes:  #330 (line in Coconut source)

        if _coconut.isinstance(looping, LoopingNever):  #332 (line in Coconut source)
            return b""  #332 (line in Coconut source)
        if _coconut.isinstance(looping, LoopingForever):  #333 (line in Coconut source)
            return _looping(LoopingRepeat(0))  #333 (line in Coconut source)
        if _coconut.isinstance(looping, LoopingRepeat):  #334 (line in Coconut source)
            times = looping.times  #334 (line in Coconut source)
            return b"\x21\xff\x0bNETSCAPE2.0\x03\x01" + pack("<HB", times, 0)  #334 (line in Coconut source)


        raise _coconut.NotImplementedError  #330 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(looping: GifLooping) -> None:  #330 (line in Coconut source)
        if _coconut.isinstance(looping, LoopingNever) or _coconut.isinstance(looping, LoopingForever) or _coconut.isinstance(looping, LoopingRepeat):  #330 (line in Coconut source)
            pass  #330 (line in Coconut source)
        else:  #330 (line in Coconut source)
            _coconut.match_must_be_total(looping)  #330 (line in Coconut source)

else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_match_params('1 looping', {"looping": 'GifLooping', "return": 'bytes'})  #331 (line in Coconut source)
    def _looping(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #330 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #330 (line in Coconut source)
        while True:  #330 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #330 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
            if not _coconut_match_check_3:  #332 (line in Coconut source)
                if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #332 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, LoopingNever):  #332 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is LoopingNever and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, LoopingNever, 'LoopingNever', 0)  #332 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #332 (line in Coconut source)
                            if not _coconut_match_kwargs:  #332 (line in Coconut source)
                                _coconut_match_check_3 = True  #332 (line in Coconut source)
                if _coconut_match_check_3:  #332 (line in Coconut source)

                    return b""  #332 (line in Coconut source)

            if not _coconut_match_check_3:  #333 (line in Coconut source)
                if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #333 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, LoopingForever):  #333 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is LoopingForever and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, LoopingForever, 'LoopingForever', 0)  #333 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #333 (line in Coconut source)
                            if not _coconut_match_kwargs:  #333 (line in Coconut source)
                                _coconut_match_check_3 = True  #333 (line in Coconut source)
                if _coconut_match_check_3:  #333 (line in Coconut source)

                    try:  #333 (line in Coconut source)
                        _coconut_tre_check_0 = _looping is _coconut_recursive_func_0  #333 (line in Coconut source)
                    except _coconut.NameError:  #333 (line in Coconut source)
                        _coconut_tre_check_0 = False  #333 (line in Coconut source)
                    if _coconut_tre_check_0:  #333 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(LoopingRepeat(0))  #333 (line in Coconut source)
                        continue  #333 (line in Coconut source)
                    else:  #333 (line in Coconut source)
                        return _coconut_tail_call_of(_looping)(LoopingRepeat(0))  #333 (line in Coconut source)


            if not _coconut_match_check_3:  #334 (line in Coconut source)
                if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #334 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, LoopingRepeat):  #334 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is LoopingRepeat and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, LoopingRepeat, 'LoopingRepeat', 1)  #334 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #334 (line in Coconut source)
                            _coconut_match_set_name_times = _coconut_match_temp_16[0]  #334 (line in Coconut source)
                            if not _coconut_match_kwargs:  #334 (line in Coconut source)
                                _coconut_match_check_3 = True  #334 (line in Coconut source)
                if _coconut_match_check_3:  #334 (line in Coconut source)
                    times = _coconut_match_set_name_times  #334 (line in Coconut source)

                    return b"\x21\xff\x0bNETSCAPE2.0\x03\x01" + pack("<HB", times, 0)  #334 (line in Coconut source)



            if _coconut_match_check_3 is False:  #330 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _looping:', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)
            return None  #330 (line in Coconut source)

    _coconut_recursive_func_0 = _looping  #330 (line in Coconut source)



if TYPE_CHECKING:  #337 (line in Coconut source)
    def _disposal_code(method: GifDisposalMethod) -> int:  #337 (line in Coconut source)

        if _coconut.isinstance(method, DisposalAny):  #339 (line in Coconut source)
            return 0  #339 (line in Coconut source)
        if _coconut.isinstance(method, DisposalDoNot):  #340 (line in Coconut source)
            return 1  #340 (line in Coconut source)
        if _coconut.isinstance(method, DisposalRestoreBackground):  #341 (line in Coconut source)
            return 2  #341 (line in Coconut source)
        if _coconut.isinstance(method, DisposalRestorePrevious):  #342 (line in Coconut source)
            return 3  #342 (line in Coconut source)
        if _coconut.isinstance(method, DisposalUnknown):  #343 (line in Coconut source)
            code = method.code  #343 (line in Coconut source)
            return code & 7  #343 (line in Coconut source)


        raise _coconut.NotImplementedError  #337 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(method: GifDisposalMethod) -> None:  #337 (line in Coconut source)
        if _coconut.isinstance(method, DisposalAny) or _coconut.isinstance(method, DisposalDoNot) or _coconut.isinstance(method, DisposalRestoreBackground) or _coconut.isinstance(method, DisposalRestorePrevious) or _coconut.isinstance(method, DisposalUnknown):  #337 (line in Coconut source)
            pass  #337 (line in Coconut source)
        else:  #337 (line in Coconut source)
            _coconut.match_must_be_total(method)  #337 (line in Coconut source)

else:  #337 (line in Coconut source)
    @_coconut_match_params('1 method', {"method": 'GifDisposalMethod', "return": 'int'})  #337 (line in Coconut source)
    def _disposal_code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #337 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
        if not _coconut_match_check_4:  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  #339 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, DisposalAny):  #339 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is DisposalAny and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, DisposalAny, 'DisposalAny', 0)  #339 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_4 = True  #339 (line in Coconut source)
            if _coconut_match_check_4:  #339 (line in Coconut source)

                return 0  #339 (line in Coconut source)

        if not _coconut_match_check_4:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1:  #340 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, DisposalDoNot):  #340 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is DisposalDoNot and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, DisposalDoNot, 'DisposalDoNot', 0)  #340 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_4 = True  #340 (line in Coconut source)
            if _coconut_match_check_4:  #340 (line in Coconut source)

                return 1  #340 (line in Coconut source)

        if not _coconut_match_check_4:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DisposalRestoreBackground):  #341 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is DisposalRestoreBackground and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, DisposalRestoreBackground, 'DisposalRestoreBackground', 0)  #341 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_4 = True  #341 (line in Coconut source)
            if _coconut_match_check_4:  #341 (line in Coconut source)

                return 2  #341 (line in Coconut source)

        if not _coconut_match_check_4:  #342 (line in Coconut source)
            if _coconut_match_args_len == 1:  #342 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, DisposalRestorePrevious):  #342 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is DisposalRestorePrevious and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, DisposalRestorePrevious, 'DisposalRestorePrevious', 0)  #342 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_4 = True  #342 (line in Coconut source)
            if _coconut_match_check_4:  #342 (line in Coconut source)

                return 3  #342 (line in Coconut source)

        if not _coconut_match_check_4:  #343 (line in Coconut source)
            if _coconut_match_args_len == 1:  #343 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DisposalUnknown):  #343 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is DisposalUnknown and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, DisposalUnknown, 'DisposalUnknown', 1)  #343 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_26[0]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_4 = True  #343 (line in Coconut source)
            if _coconut_match_check_4:  #343 (line in Coconut source)
                code = _coconut_match_set_name_code  #343 (line in Coconut source)

                return code & 7  #343 (line in Coconut source)



        if _coconut_match_check_4 is False:  #337 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _disposal_code:', _coconut_match_args, _coconut_match_kwargs)  #337 (line in Coconut source)




def _written_frame(shared: Maybe[Image[T.Any]], frame: GifFrame) -> bytes:  #346 (line in Coconut source)
    img, clear = frame.gfPixels, frame.gfTransparent  #347 (line in Coconut source)
    own = frame.gfPalette.x if (isinstance)(frame.gfPalette, Just) else None  #348 (line in Coconut source)
    disposal = _disposal_code(frame.gfDisposal)  #349 (line in Coconut source)
    plain = (isinstance)(clear, Nothing) and disposal == 0 and frame.gfDelay == 0  #350 (line in Coconut source)
    index = clear.x if (isinstance)(clear, Just) else None  #351 (line in Coconut source)
    control = pack("<BBBBHBB", 0x21, 0xF9, 4, disposal << 2 | (index is not None), frame.gfDelay, (0 if index is None else index), 0)  #352 (line in Coconut source)
    key_size = max(2, _table_bits(((shared.x if (isinstance)(shared, Just) else greyPalette) if own is None else own)))  #353 (line in Coconut source)
    squeezed = lzw_encode(img.imageData, key_size)  #354 (line in Coconut source)
    return b"".join([  #355 (line in Coconut source)
        b"" if plain else control,  #356 (line in Coconut source)
        pack("<BHHHH", 0x2C, frame.gfXOffset, frame.gfYOffset, img.imageWidth, img.imageHeight),  #357 (line in Coconut source)
        b"\0" if own is None else bytes([128 | _table_bits(own) - 1,]) + _table(own),  #358 (line in Coconut source)
        bytes([key_size,]),  #359 (line in Coconut source)
        *(bytes([len(part),]) + part for part in (squeezed[i:i + 255] for i in range(0, len(squeezed), 255))),  #360 (line in Coconut source)
        b"\0"])  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written_frame)  #346 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def encodeComplexGifImage(spec: GifEncode) -> Either[str, bytes]:  #365 (line in Coconut source)
    """
    encodeComplexGifImage :: GifEncode -> Either String ByteString
    """  #368 (line in Coconut source)
    problem = _checked(spec)  #369 (line in Coconut source)
    if problem is not None:  #370 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problem)  #371 (line in Coconut source)
    shared = spec.gePalette  #372 (line in Coconut source)
    flags = 128 | 7 << 4 | _table_bits(shared.x) - 1 if (isinstance)(shared, Just) else 7 << 4 | 7  #373 (line in Coconut source)
    background = spec.geBackground.x if (isinstance)(spec.geBackground, Just) else 0  #374 (line in Coconut source)
    return _coconut_tail_call_of(Right)(b"".join([  #375 (line in Coconut source)
        b"GIF87a" if len(spec.geFrames) == 1 else b"GIF89a",  #376 (line in Coconut source)
        pack("<HHBBB", spec.geWidth, spec.geHeight, flags, background, 0),  #377 (line in Coconut source)
        _table(shared.x) if (isinstance)(shared, Just) else b"",  #378 (line in Coconut source)
        _looping(spec.geLooping),  #379 (line in Coconut source)
        *map(_coconut_partial(_written_frame, shared), spec.geFrames),  #380 (line in Coconut source)
        b"\x3b"]))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeComplexGifImage)  #365 (line in Coconut source)


@_coconut_tco  #385 (line in Coconut source)
def encodeGifImages(  #385 (line in Coconut source)
    looping: GifLooping, frames: _coconut.typing.Sequence[(_coconut.typing.Tuple[Image[PixelRGB8], GifDelay, Image[Pixel8]])]  #386 (line in Coconut source)
    ) -> Either[str, bytes]:  #387 (line in Coconut source)
    """
    encodeGifImages :: GifLooping -> [(Palette, GifDelay, Image Pixel8)] -> Either String ByteString
    """  #390 (line in Coconut source)
    if not frames:  #391 (line in Coconut source)
        return _coconut_tail_call_of(Left)("No image in list")  #392 (line in Coconut source)
    first_palette, _, first = frames[0]  #393 (line in Coconut source)
    if any(((img.imageWidth, img.imageHeight) != (first.imageWidth, first.imageHeight) for _, _, img in frames)):  #394 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Gif images have different size")  #395 (line in Coconut source)
    return _coconut_tail_call_of(encodeComplexGifImage)(GifEncode(first.imageWidth, first.imageHeight, Just(first_palette), Nothing(), looping, [  #396 (line in Coconut source)
        GifFrame(0, 0, Nothing() if palette == first_palette else Just(palette), Nothing(), delay, DisposalAny(), img)  #397 (line in Coconut source)
        for palette, delay, img in frames]))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifImages)  #385 (line in Coconut source)


def encodeGifImage(img: Image[Pixel8]) -> bytes:  #402 (line in Coconut source)
    """
    encodeGifImage :: Image Pixel8 -> ByteString
    -- in greys
    """  #406 (line in Coconut source)
    _coconut_case_match_to_2 = encodeGifImageWithPalette(img, greyPalette)  #407 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #408 (line in Coconut source)
    if TYPE_CHECKING:  #408 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #408 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #408 (line in Coconut source)
        contents = _coconut_sentinel  #408 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right):  #408 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #408 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #408 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_27[0]  #408 (line in Coconut source)
            _coconut_case_match_check_2 = True  #408 (line in Coconut source)
    if _coconut_case_match_check_2:  #408 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #408 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #408 (line in Coconut source)
        return contents  #409 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #410 (line in Coconut source)
        if TYPE_CHECKING:  #410 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #410 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_sentinel  #410 (line in Coconut source)
            problem = _coconut_sentinel  #410 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left):  #410 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #410 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_28[0]  #410 (line in Coconut source)
                _coconut_case_match_check_2 = True  #410 (line in Coconut source)
        if _coconut_case_match_check_2:  #410 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #410 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #410 (line in Coconut source)
            raise ValueError(problem)  #411 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #407 (line in Coconut source)
        if TYPE_CHECKING:  #407 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #407 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #407 (line in Coconut source)
                _coconut.match_already_handled()  #407 (line in Coconut source)
            else:  #407 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #407 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifImage)  #402 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def encodeGifImageWithPalette(img: Image[Pixel8], palette: Image[PixelRGB8]) -> Either[str, bytes]:  #414 (line in Coconut source)
    """
    encodeGifImageWithPalette :: Image Pixel8 -> Palette -> Either String ByteString
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImages)(LoopingNever(), [(palette, 0, img),])  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifImageWithPalette)  #414 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def writeGifImage(path: str, img: Image[Pixel8]) -> IO[Unit]:  #421 (line in Coconut source)
    """
    writeGifImage :: FilePath -> Image Pixel8 -> IO ()
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeGifImage(img))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifImage)  #421 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def writeGifImages(  #428 (line in Coconut source)
    path: str, looping: GifLooping, frames: _coconut.typing.Sequence[(_coconut.typing.Tuple[Image[PixelRGB8], GifDelay, Image[Pixel8]])]  #429 (line in Coconut source)
    ) -> Either[str, IO[Unit]]:  #430 (line in Coconut source)
    """
    writeGifImages :: FilePath -> GifLooping -> [(Palette, GifDelay, Image Pixel8)] -> Either String (IO ())
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImages(looping, frames).__fmap__)(_coconut_partial(writeFile, path))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifImages)  #428 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def writeGifImageWithPalette(path: str, img: Image[Pixel8], palette: Image[PixelRGB8]) -> Either[str, IO[Unit]]:  #437 (line in Coconut source)
    """
    writeGifImageWithPalette :: FilePath -> Image Pixel8 -> Palette -> Either String (IO ())
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImageWithPalette(img, palette).__fmap__)(_coconut_partial(writeFile, path))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifImageWithPalette)  #437 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def writeComplexGifImage(path: str, spec: GifEncode) -> Either[str, IO[Unit]]:  #444 (line in Coconut source)
    """
    writeComplexGifImage :: FilePath -> GifEncode -> Either String (IO ())
    """  #447 (line in Coconut source)
    return _coconut_tail_call_of(encodeComplexGifImage(spec).__fmap__)(_coconut_partial(writeFile, path))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeComplexGifImage)  #444 (line in Coconut source)


__all__ = [  #451 (line in Coconut source)
    "GifDelay",  #452 (line in Coconut source)
    "DisposalAny",  #453 (line in Coconut source)
    "DisposalDoNot",  #454 (line in Coconut source)
    "DisposalRestoreBackground",  #455 (line in Coconut source)
    "DisposalRestorePrevious",  #456 (line in Coconut source)
    "DisposalUnknown",  #457 (line in Coconut source)
    "LoopingNever",  #458 (line in Coconut source)
    "LoopingForever",  #459 (line in Coconut source)
    "LoopingRepeat",  #460 (line in Coconut source)
    "GifDisposalMethod",  #461 (line in Coconut source)
    "GifLooping",  #462 (line in Coconut source)
    "GifFrame",  #463 (line in Coconut source)
    "GifEncode",  #464 (line in Coconut source)
    "decodeGif",  #465 (line in Coconut source)
    "decodeGifWithMetadata",  #466 (line in Coconut source)
    "decodeGifWithPaletteAndMetadata",  #467 (line in Coconut source)
    "decodeGifImages",  #468 (line in Coconut source)
    "getDelaysGifImages",  #469 (line in Coconut source)
    "encodeComplexGifImage",  #470 (line in Coconut source)
    "encodeGifImages",  #471 (line in Coconut source)
    "encodeGifImage",  #472 (line in Coconut source)
    "encodeGifImageWithPalette",  #473 (line in Coconut source)
    "writeGifImage",  #474 (line in Coconut source)
    "writeGifImages",  #475 (line in Coconut source)
    "writeGifImageWithPalette",  #476 (line in Coconut source)
    "writeComplexGifImage"]  #477 (line in Coconut source)
