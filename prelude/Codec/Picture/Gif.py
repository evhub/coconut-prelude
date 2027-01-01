#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb43c3a8e

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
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
from prelude.Codec.Picture.LZW import lzw_decode  #23 (line in Coconut source)
from prelude.Codec.Picture.LZW import lzw_encode  #23 (line in Coconut source)
from prelude.Codec.Picture.Metadata import basicMetadata  #24 (line in Coconut source)
from prelude.Codec.Picture.Metadata import Metadatas  #24 (line in Coconut source)
from prelude.Codec.Picture.Metadata import SourceGif  #24 (line in Coconut source)
from prelude.Codec.Picture.Types import Image  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import IndexedImage  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import palettedToTrueColor  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import PalettedImage  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import Pixel8  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGB8  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import PixelRGBA8  #25 (line in Coconut source)
from prelude.Codec.Picture.Types import TrueColorImage  #25 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #35 (line in Coconut source)

#: type GifDelay = Int
#: -- in hundredths of a second
if TYPE_CHECKING:  #39 (line in Coconut source)
    GifDelay = _coconut.TypeAliasType("GifDelay", 'int')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    GifDelay = _coconut_type_alias('GifDelay', 'int', _coconut.globals())  #39 (line in Coconut source)



class _coconut_union_GifDisposalMethod(_coconut.union_base):  #42 (line in Coconut source)
    """
    data GifDisposalMethod
    -- what happens to a frame before the next one is drawn
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DisposalAny], _coconut.typing.Type[DisposalDoNot], _coconut.typing.Type[DisposalRestoreBackground], _coconut.typing.Type[DisposalRestorePrevious], _coconut.typing.Type[DisposalUnknown]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GifDisposalMethod]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('DisposalAny', 'DisposalDoNot', 'DisposalRestoreBackground', 'DisposalRestorePrevious', 'DisposalUnknown')  #42 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GifDisposalMethod = _coconut.class_named(_coconut_py_str('GifDisposalMethod'))(_coconut_union_GifDisposalMethod)  #42 (line in Coconut source)
class DisposalAny(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalAny", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class DisposalDoNot(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalDoNot", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class DisposalRestoreBackground(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalRestoreBackground", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class DisposalRestorePrevious(_coconut_union_GifDisposalMethod, _coconut.collections.namedtuple("DisposalRestorePrevious", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class DisposalUnknown(_coconut_union_GifDisposalMethod, _coconut.NamedTuple("DisposalUnknown", [("code", 'int')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('code',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        code: int  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code',))  #51 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    GifDisposalMethod: _coconut.typing.TypeAlias = DisposalAny | DisposalDoNot | DisposalRestoreBackground | DisposalRestorePrevious | DisposalUnknown  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_GifDisposalMethod.__union_variants__ = (DisposalAny, DisposalDoNot, DisposalRestoreBackground, DisposalRestorePrevious, DisposalUnknown)  #42 (line in Coconut source)
    _coconut_union_GifDisposalMethod.__union__ = _coconut_union_GifDisposalMethod  #42 (line in Coconut source)
    GifDisposalMethod = _coconut_union_GifDisposalMethod  #42 (line in Coconut source)

class _coconut_union_GifLooping(_coconut.union_base):  #54 (line in Coconut source)
    """
    data GifLooping
    """  #57 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LoopingNever], _coconut.typing.Type[LoopingForever], _coconut.typing.Type[LoopingRepeat]], ...]]'  #54 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GifLooping]]'  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        _coconut_union_variants = ('LoopingNever', 'LoopingForever', 'LoopingRepeat')  #54 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GifLooping = _coconut.class_named(_coconut_py_str('GifLooping'))(_coconut_union_GifLooping)  #54 (line in Coconut source)
class LoopingNever(_coconut_union_GifLooping, _coconut.collections.namedtuple("LoopingNever", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class LoopingForever(_coconut_union_GifLooping, _coconut.collections.namedtuple("LoopingForever", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class LoopingRepeat(_coconut_union_GifLooping, _coconut.NamedTuple("LoopingRepeat", [("times", 'int')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('times',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        times: int  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (times,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('times',))  #60 (line in Coconut source)


if TYPE_CHECKING:  #54 (line in Coconut source)
    GifLooping: _coconut.typing.TypeAlias = LoopingNever | LoopingForever | LoopingRepeat  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _coconut_union_GifLooping.__union_variants__ = (LoopingNever, LoopingForever, LoopingRepeat)  #54 (line in Coconut source)
    _coconut_union_GifLooping.__union__ = _coconut_union_GifLooping  #54 (line in Coconut source)
    GifLooping = _coconut_union_GifLooping  #54 (line in Coconut source)

class GifFrame(_coconut.NamedTuple("GifFrame", [("gfXOffset", 'int'), ("gfYOffset", 'int'), ("gfPalette", 'Maybe[Image[PixelRGB8]]'), ("gfTransparent", 'Maybe[int]'), ("gfDelay", 'int'), ("gfDisposal", 'GifDisposalMethod'), ("gfPixels", 'Image[Pixel8]')])):  #63 (line in Coconut source)
    """
    data GifFrame
    -- the palette can be left out if the whole file has one, and
    --  gfTransparent is the index of a color that isn't drawn
    """  #76 (line in Coconut source)


    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('gfXOffset', 'gfYOffset', 'gfPalette', 'gfTransparent', 'gfDelay', 'gfDisposal', 'gfPixels')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        gfXOffset: int  #63 (line in Coconut source)
        gfYOffset: int  #63 (line in Coconut source)
        gfPalette: Maybe[Image[PixelRGB8]]  #63 (line in Coconut source)
        gfTransparent: Maybe[int]  #63 (line in Coconut source)
        gfDelay: int  #63 (line in Coconut source)
        gfDisposal: GifDisposalMethod  #63 (line in Coconut source)
        gfPixels: Image[Pixel8]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (gfXOffset, gfYOffset, gfPalette, gfTransparent, gfDelay, gfDisposal, gfPixels,) = _coconut.data_field_getters(7)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('gfXOffset', 'gfYOffset', 'gfPalette', 'gfTransparent', 'gfDelay', 'gfDisposal', 'gfPixels'))  #63 (line in Coconut source)

class GifEncode(_coconut.NamedTuple("GifEncode", [("geWidth", 'int'), ("geHeight", 'int'), ("gePalette", 'Maybe[Image[PixelRGB8]]'), ("geBackground", 'Maybe[int]'), ("geLooping", 'GifLooping'), ("geFrames", '_coconut.typing.Sequence[GifFrame]')])):  #79 (line in Coconut source)
    """
    data GifEncode
    -- everything that a GIF file can have, for encodeComplexGifImage
    """  #90 (line in Coconut source)


    # Reading:


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('geWidth', 'geHeight', 'gePalette', 'geBackground', 'geLooping', 'geFrames')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        geWidth: int  #79 (line in Coconut source)
        geHeight: int  #79 (line in Coconut source)
        gePalette: Maybe[Image[PixelRGB8]]  #79 (line in Coconut source)
        geBackground: Maybe[int]  #79 (line in Coconut source)
        geLooping: GifLooping  #79 (line in Coconut source)
        geFrames: _coconut.typing.Sequence[GifFrame]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (geWidth, geHeight, gePalette, geBackground, geLooping, geFrames,) = _coconut.data_field_getters(6)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('geWidth', 'geHeight', 'gePalette', 'geBackground', 'geLooping', 'geFrames'))  #79 (line in Coconut source)

class _Control(_coconut.NamedTuple("_Control", [("disposal", 'int'), ("transparent", '_coconut.typing.Optional[int]'), ("delay", 'int')])):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('disposal', 'transparent', 'delay')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        disposal: int  #96 (line in Coconut source)
        transparent: _coconut.typing.Optional[int]  #96 (line in Coconut source)
        delay: int  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (disposal, transparent, delay,) = _coconut.data_field_getters(3)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    def __new__(cls, disposal: int=0, transparent: _coconut.typing.Optional[int]=None, delay: int=0):  #96 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (disposal, transparent, delay))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #96 (line in Coconut source)
        _field_defaults = {"disposal": __new__.__defaults__[0], "transparent": __new__.__defaults__[1], "delay": __new__.__defaults__[2]}  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('disposal', 'transparent', 'delay'))  #96 (line in Coconut source)


class _Frame(_coconut.NamedTuple("_Frame", [("control", '_Control'), ("left", 'int'), ("top", 'int'), ("width", 'int'), ("height", 'int'), ("palette", '_coconut.typing.Optional[bytes]'), ("indices", 'bytes')])):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('control', 'left', 'top', 'width', 'height', 'palette', 'indices')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        control: _Control  #99 (line in Coconut source)
        left: int  #99 (line in Coconut source)
        top: int  #99 (line in Coconut source)
        width: int  #99 (line in Coconut source)
        height: int  #99 (line in Coconut source)
        palette: _coconut.typing.Optional[bytes]  #99 (line in Coconut source)
        indices: bytes  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (control, left, top, width, height, palette, indices,) = _coconut.data_field_getters(7)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('control', 'left', 'top', 'width', 'height', 'palette', 'indices'))  #99 (line in Coconut source)


class _Gif(_coconut.NamedTuple("_Gif", [("width", 'int'), ("height", 'int'), ("palette", '_coconut.typing.Optional[bytes]'), ("background", 'int'), ("frames", '_coconut.typing.Sequence[_Frame]')])):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('width', 'height', 'palette', 'background', 'frames')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        width: int  #110 (line in Coconut source)
        height: int  #110 (line in Coconut source)
        palette: _coconut.typing.Optional[bytes]  #110 (line in Coconut source)
        background: int  #110 (line in Coconut source)
        frames: _coconut.typing.Sequence[_Frame]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height, palette, background, frames,) = _coconut.data_field_getters(5)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height', 'palette', 'background', 'frames'))  #110 (line in Coconut source)


def _sub_blocks(contents: bytes, at: int) -> (_coconut.typing.Tuple[bytes, int]):  #113 (line in Coconut source)
    """The contents of blocks that each start with their sizes, and where they end."""  #114 (line in Coconut source)

    def next_block(start: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), _coconut.typing.Optional[int]])]:  #116 (line in Coconut source)
        if start is None:  #117 (line in Coconut source)
            return None  #118 (line in Coconut source)
        size = take_bytes(contents, start, 1)[0]  #119 (line in Coconut source)
        return ((start, size), start + 1 + size if size else None)  #120 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_block, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #116 (line in Coconut source)


    blocks = list(unfold(next_block, at))  #122 (line in Coconut source)
    return (  #123 (line in Coconut source)
        b"".join((contents[start + 1:start + 1 + size] for start, size in blocks)),  #124 (line in Coconut source)
        blocks[-1][0] + 1)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sub_blocks)  #113 (line in Coconut source)


def _colors(contents: bytes, at: int, flags: int) -> (_coconut.typing.Tuple[_coconut.typing.Optional[bytes], int]):  #129 (line in Coconut source)
    """A palette, if the flags say that there is one, and where it ends."""  #130 (line in Coconut source)
    size = 3 << (flags & 7) + 1  #131 (line in Coconut source)
    return (take_bytes(contents, at, size), at + size) if flags & 128 else (None, at)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colors)  #129 (line in Coconut source)


def _read(contents: bytes) -> _Gif:  #135 (line in Coconut source)
    if contents[:6] not in (b"GIF87a", b"GIF89a"):  #136 (line in Coconut source)
        raise ImageError(f"Invalid Gif signature : {contents[:6].decode('latin-1')}")  #137 (line in Coconut source)
    width, height, flags, background = unpack_from("<HHBB", contents, 6)  #138 (line in Coconut source)
    palette, start = _colors(contents, 13, flags)  #139 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0')  #141 (line in Coconut source)
    def next_frames(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #141 (line in Coconut source)
        """The frames in a block, and what goes on after it."""  #142 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_match_set_name_at = _coconut.unmatched  #141 (line in Coconut source)
            _coconut_match_set_name_control = _coconut.unmatched  #141 (line in Coconut source)
            at = _coconut.unmatched  #141 (line in Coconut source)
            control = _coconut.unmatched  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_frames((at, control))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #141 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_frames((at, control))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
        _coconut_match_set_name_at = _coconut_match_temp_0[0]  #141 (line in Coconut source)
        _coconut_match_set_name_control = _coconut_match_temp_0[1]  #141 (line in Coconut source)
        if _coconut_match_kwargs:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('def next_frames((at, control))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
        at = _coconut_match_set_name_at  #141 (line in Coconut source)
        control = _coconut_match_set_name_control  #141 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #141 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def next_frames((at, control))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)


        _coconut_case_match_to_0 = tuple(contents[at:at + 2])  #143 (line in Coconut source)
        _coconut_match_iterators_0 = _coconut_match_iterators()  #144 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
        if not TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #144 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #144 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0x21) and (_coconut_case_match_to_0[1] == 0xF9):  #144 (line in Coconut source)
                _coconut_case_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #144 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #144 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0x21, 0xF9)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
            inside, after = _sub_blocks(contents, at + 2)  #145 (line in Coconut source)
            bits, delay, index = unpack_from("<BHB", inside)  #146 (line in Coconut source)
            return ([],  #147 (line in Coconut source)
                (after, _Control(bits >> 2 & 7, index if bits & 1 else None, delay)))  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #151 (line in Coconut source)
                if TYPE_CHECKING:  #151 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #151 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0x21):  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
                if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #151 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #151 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #151 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0x21, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                return ([], (_sub_blocks(contents, at + 2)[1], control))  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #153 (line in Coconut source)
                if TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #153 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0x2C):  #153 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)
                if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #153 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #153 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (0x2C, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
                frame, end = _frame(contents, at + 1, control)  #154 (line in Coconut source)
                return ([frame,], (end, _Control()))  #155 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #156 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #156 (line in Coconut source)
            _coconut_case_match_check_0 = True  #156 (line in Coconut source)
            _coconut_match_temp_1 = False  #156 (line in Coconut source)
            _coconut_match_temp_2 = False  #156 (line in Coconut source)
            _coconut_match_temp_3 = False  #156 (line in Coconut source)
            _coconut_match_temp_4 = False  #156 (line in Coconut source)
            if _coconut_case_match_check_0:  #156 (line in Coconut source)
                _coconut_case_match_check_0 = False  #156 (line in Coconut source)
                if not _coconut_case_match_check_0:  #156 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #156 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #156 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #156 (line in Coconut source)
                        _coconut_match_temp_1 = True  #156 (line in Coconut source)

                if not _coconut_case_match_check_0:  #156 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #156 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_0), _coconut_case_match_to_0)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #156 (line in Coconut source)
                        if (_coconut.len(_coconut_match_temp_5) >= 1) and (_coconut_match_temp_5[0] == 0x3B):  #156 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #156 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #156 (line in Coconut source)
                        _coconut_match_temp_2 = True  #156 (line in Coconut source)

                if not _coconut_case_match_check_0:  #156 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == 0):  #156 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #156 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #156 (line in Coconut source)
                        _coconut_match_temp_3 = True  #156 (line in Coconut source)

                if not _coconut_case_match_check_0:  #156 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == 0) and (_coconut_case_match_to_0[1] == 0x3B):  #156 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #156 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #156 (line in Coconut source)
                        _coconut_match_temp_4 = True  #156 (line in Coconut source)

            if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #156 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_1 or _coconut_match_temp_2 or _coconut_match_temp_3 or _coconut_match_temp_4):  #156 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case () or (0x3B, *_) or (0,) or (0, 0x3B)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
                return None  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #158 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut.unmatched  #158 (line in Coconut source)
                kind = _coconut.unmatched  #158 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #158 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_case_match_to_0), _coconut_case_match_to_0)) if TYPE_CHECKING or _coconut_type(_coconut_case_match_to_0) is not _coconut.list else _coconut_case_match_to_0  #158 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_6) >= 1:  #158 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_6[0]  #158 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_case_match_check_0:  #158 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #158 (line in Coconut source)
            if _coconut_case_match_check_0 and _coconut_match_iterators_0 and not TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_match_iterators_0.clear()  #158 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #158 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (kind, *_)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
                raise ImageError(f"Unrecognized gif block {kind} @{at}")  #159 (line in Coconut source)

    if TYPE_CHECKING:  #141 (line in Coconut source)
        @_coconut_match_signature(next_frames)  # type: ignore  #141 (line in Coconut source)
        def next_frames(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #141 (line in Coconut source)


    return _Gif(  #161 (line in Coconut source)
        width,  #162 (line in Coconut source)
        height,  #163 (line in Coconut source)
        palette,  #164 (line in Coconut source)
        background,  #165 (line in Coconut source)
        list(flatten(unfold(next_frames, (start, _Control())))))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #135 (line in Coconut source)


def _frame(contents: bytes, at: int, control: _Control) -> (_coconut.typing.Tuple[_Frame, int]):  #170 (line in Coconut source)
    left, top, width, height, flags = unpack_from("<HHHHB", contents, at)  #171 (line in Coconut source)
    palette, start = _colors(contents, at + 9, flags)  #172 (line in Coconut source)
    squeezed, after = _sub_blocks(contents, start + 1)  #173 (line in Coconut source)
    key_size = contents[start]  #174 (line in Coconut source)
    if key_size > 11:  #175 (line in Coconut source)
        raise ImageError("Invalid size of codes")  #176 (line in Coconut source)
    plain = lzw_decode(squeezed, key_size, width * height).ljust(width * height, b"\0")  #177 (line in Coconut source)
    indices = _in_order(plain, width, height) if flags & 64 else plain  #178 (line in Coconut source)
    return (_Frame(control, left, top, width, height, palette, indices), after)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame)  #170 (line in Coconut source)


def _in_order(contents: bytes, width: int, height: int) -> bytes:  #182 (line in Coconut source)
    """The rows of an interlaced image: every eighth, then those between them, and so on."""  #183 (line in Coconut source)
    stored = [  #184 (line in Coconut source)
        y  #185 (line in Coconut source)
        for start, step in ((0, 8), (4, 8), (2, 4), (1, 2))  #186 (line in Coconut source)
        for y in range(start, height, step)]  #187 (line in Coconut source)
    rows = sorted(enumerate(stored), key=_coconut.operator.itemgetter((1)))  #189 (line in Coconut source)
    return b"".join((contents[i * width:(i + 1) * width] for i, _ in rows))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #182 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _images(gif: _Gif) -> _coconut.typing.Iterable[PalettedImage]:  #193 (line in Coconut source)
    """What's on the screen after each frame. (Only an image that's alone on the screen keeps its palette.)"""  #194 (line in Coconut source)
    if not gif.frames:  #195 (line in Coconut source)
        return []  #196 (line in Coconut source)
    first = gif.frames[0]  #197 (line in Coconut source)
    clear = first.control.transparent is not None  #198 (line in Coconut source)
    pixel_type, each = (PixelRGBA8, 4) if clear else (PixelRGB8, 3)  #199 (line in Coconut source)
    shared = gif.palette or greyPalette.imageData  #200 (line in Coconut source)
    behind = (  #201 (line in Coconut source)
        gif.palette[gif.background * 3:gif.background * 3 + 3] if gif.palette else b"")  #202 (line in Coconut source)
    background = bytes(4) if clear else behind.ljust(3, b"\0")  #204 (line in Coconut source)

    @_coconut_match_params('1 _coconut_match_arg_0, frame')  #206 (line in Coconut source)
    def draw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #206 (line in Coconut source)
        """What the next frame is drawn over, and what this one shows, as rows of pixels."""  #207 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_match_set_name_under = _coconut.unmatched  #206 (line in Coconut source)
            _coconut_match_set_name_frame = _coconut.unmatched  #206 (line in Coconut source)
            under = _coconut.unmatched  #206 (line in Coconut source)
            frame = _coconut.unmatched  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("frame" in _coconut_match_kwargs))):  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('def draw((under, _), frame)', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #206 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("frame")  #206 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('def draw((under, _), frame)', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)
        _coconut_match_set_name_under = _coconut_match_temp_7[0]  #206 (line in Coconut source)
        _coconut_match_set_name_frame = _coconut_match_temp_8  #206 (line in Coconut source)
        if _coconut_match_kwargs:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('def draw((under, _), frame)', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)
        under = _coconut_match_set_name_under  #206 (line in Coconut source)
        frame = _coconut_match_set_name_frame  #206 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #206 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def draw((under, _), frame)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)


        painted, kept = _painted(frame, frame.palette or shared, each)  #208 (line in Coconut source)
        start, size = frame.left * each, frame.width * each  #209 (line in Coconut source)

        def drawn(y: int, row: bytes) -> bytes:  #211 (line in Coconut source)
            at = (y - frame.top) * size  #212 (line in Coconut source)
            old = row[start:start + size]  #213 (line in Coconut source)
            line = painted[at:at + len(old)]  #214 (line in Coconut source)
            return (  #215 (line in Coconut source)
                row[:start]  #216 (line in Coconut source)
                + (_over(old, line, kept[at:at + len(old)]) if kept else line)  #217 (line in Coconut source)
                + row[start + size:])  #218 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"int": lambda: int, "bytes": lambda: bytes})  #211 (line in Coconut source)


        def cleared(row: bytes) -> bytes:  #221 (line in Coconut source)
            return (row[:start]  #222 (line in Coconut source)
                + (background * frame.width)[:len(row) - start]  #223 (line in Coconut source)
                + row[start + size:])  #224 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(cleared, None, lambda: {"bytes": lambda: bytes})  #221 (line in Coconut source)


        inside = range(frame.top, frame.top + frame.height)  #227 (line in Coconut source)
        shown = [drawn(y, row) if y in inside else row for y, row in enumerate(under)]  #228 (line in Coconut source)
        _coconut_case_match_to_1 = frame.control.disposal  #229 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #230 (line in Coconut source)
        if _coconut_case_match_to_1 == 2:  #230 (line in Coconut source)
            _coconut_case_match_check_1 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #230 (line in Coconut source)
            return ([  #231 (line in Coconut source)
                    cleared(row) if y in inside else row  #233 (line in Coconut source)
                    for y, row in enumerate(shown)],  #234 (line in Coconut source)
                shown)  #236 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #238 (line in Coconut source)
            if _coconut_case_match_to_1 == 3:  #238 (line in Coconut source)
                _coconut_case_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #238 (line in Coconut source)
                return (under, shown)  #239 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #240 (line in Coconut source)
            return (shown, shown)  #241 (line in Coconut source)

    if TYPE_CHECKING:  #206 (line in Coconut source)
        @_coconut_match_signature(draw)  # type: ignore  #206 (line in Coconut source)
        def draw(_coconut_match_arg_0: _coconut.typing.Any, /, frame: _coconut.typing.Any): ...  #206 (line in Coconut source)


    def screens(start: T.List[bytes], frames: _coconut.typing.Sequence[_Frame]) -> _coconut.typing.Iterable[PalettedImage]:  #243 (line in Coconut source)
        return (TrueColorImage(Image(gif.width, gif.height, b"".join(shown), pixel_type))  #244 (line in Coconut source)
            for _, shown in _coconut_iter_getitem(scan(draw, frames, (start, start)), _coconut.slice(1, None)))  #245 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(screens, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "_coconut": lambda: _coconut, "_Frame": lambda: _Frame, "PalettedImage": lambda: PalettedImage})  #243 (line in Coconut source)


    if clear or (first.left, first.top, first.width, first.height) != (  #248 (line in Coconut source)
        0, 0, gif.width, gif.height):  #249 (line in Coconut source)
        return _coconut_tail_call_of(screens)([background * gif.width,] * gif.height, gif.frames)  #251 (line in Coconut source)
    colors = first.palette or shared  #252 (line in Coconut source)
    indexed = IndexedImage(  #253 (line in Coconut source)
        Image(gif.width, gif.height, first.indices, Pixel8),  #254 (line in Coconut source)
        Image(len(colors) // 3, 1, colors, PixelRGB8))  #255 (line in Coconut source)
    if len(gif.frames) == 1:  #257 (line in Coconut source)
        return [indexed,]  #258 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [indexed,], lambda: _coconut_iter_getitem(screens([background * gif.width,] * gif.height, gif.frames), _coconut.slice(1, None)))))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_images)  #193 (line in Coconut source)


def _painted(frame: _Frame, palette: bytes, each: int) -> (_coconut.typing.Tuple[bytes, bytes]):  #262 (line in Coconut source)
    """A frame's pixels, and which of their bits are to come from what's under them (or nothing, if none are)."""  #263 (line in Coconut source)
    transparent = frame.control.transparent  #264 (line in Coconut source)
    # (indices outside of the palette are its first color)
    tables = [  #266 (line in Coconut source)
        (plane + plane[:1] * 256)[:256]  #267 (line in Coconut source)
        for plane in (palette[0::3], palette[1::3], palette[2::3], b"\xff")[:each]]  #268 (line in Coconut source)
    seen = lambda table: table if transparent is None else table[  #270 (line in Coconut source)
        :transparent  #271 (line in Coconut source)
        ] + b"\0" + table[transparent + 1:]  #272 (line in Coconut source)
    painted = interleaved((frame.indices.translate(seen(table)) for table in tables))  #273 (line in Coconut source)
    if transparent is None or transparent not in frame.indices:  #274 (line in Coconut source)
        return (painted, b"")  #275 (line in Coconut source)
    hidden = frame.indices.translate(  #276 (line in Coconut source)
        bytes(transparent) + b"\xff" + bytes(255 - transparent))  #277 (line in Coconut source)
    return (painted, interleaved([hidden,] * each))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_painted)  #262 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _over(old: bytes, line: bytes, kept: bytes) -> bytes:  #282 (line in Coconut source)
    """A row over another, some of whose bits are kept."""  #283 (line in Coconut source)
    return _coconut_tail_call_of((big_endian(old) & big_endian(kept) | big_endian(line)).to_bytes)(len(old), "big")  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over)  #282 (line in Coconut source)


def _decode(contents: bytes) -> (_coconut.typing.Tuple[PalettedImage, Metadatas]):  #287 (line in Coconut source)
    gif = _read(contents)  #288 (line in Coconut source)
    if not gif.frames:  #289 (line in Coconut source)
        raise ImageError("No image in gif file")  #290 (line in Coconut source)
    return (  #291 (line in Coconut source)
        _coconut_iter_getitem(_images(gif._replace(frames=gif.frames[:1])), 0),  #292 (line in Coconut source)
        basicMetadata(SourceGif(), gif.width, gif.height))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #287 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def decodeGif(contents: bytes) -> Either[str, Image[T.Any]]:  #297 (line in Coconut source)
    """
    decodeGif :: ByteString -> Either String DynamicImage
    -- the first image
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(decodeGifWithMetadata(contents).__fmap__)(_coconut.operator.itemgetter((0)))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGif)  #297 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def decodeGifWithMetadata(contents: bytes) -> Either[str, (_coconut.typing.Tuple[Image[T.Any], Metadatas])]:  #305 (line in Coconut source)
    """
    decodeGifWithMetadata :: ByteString -> Either String (DynamicImage, Metadatas)
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(decodeGifWithPaletteAndMetadata(contents).__fmap__)(  #309 (line in Coconut source)
        lambda found: (palettedToTrueColor(found[0]), found[1]))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGifWithMetadata)  #305 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def decodeGifWithPaletteAndMetadata(  #314 (line in Coconut source)
    contents: bytes  #315 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[PalettedImage, Metadatas])]:  #316 (line in Coconut source)
    """
    decodeGifWithPaletteAndMetadata :: ByteString -> Either String (PalettedImage, Metadatas)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_decode, contents)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGifWithPaletteAndMetadata)  #314 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def decodeGifImages(contents: bytes) -> Either[str, T.List[Image[T.Any]]]:  #323 (line in Coconut source)
    """
    decodeGifImages :: ByteString -> Either String [DynamicImage]
    -- everything that an animation shows
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(_coconut_base_compose(_read, (_images, 0, False), (_coconut_builtin_partial(map, palettedToTrueColor), 0, False), (list, 0, False)), contents)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeGifImages)  #323 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def getDelaysGifImages(contents: bytes) -> Either[str, T.List[GifDelay]]:  #331 (line in Coconut source)
    """
    getDelaysGifImages :: ByteString -> Either String [GifDelay]
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(decoding)(  #335 (line in Coconut source)
        lambda contents: [frame.control.delay for frame in _read(contents).frames], contents)  #336 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDelaysGifImages)  #331 (line in Coconut source)


if TYPE_CHECKING:  #343 (line in Coconut source)
    def _checked(spec: GifEncode) -> _coconut.typing.Optional[str]:  #343 (line in Coconut source)
        """What's wrong with what's to be written, if anything is."""  #343 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #343 (line in Coconut source)
            if _coconut.isinstance(spec, GifEncode):  #343 (line in Coconut source)
                pass  #343 (line in Coconut source)
            else:  #343 (line in Coconut source)
                _coconut.match_must_be_total(spec)  #343 (line in Coconut source)
        if _coconut.isinstance(spec, GifEncode):  #347 (line in Coconut source)
            width = spec.geWidth  #347 (line in Coconut source)
            height = spec.geHeight  #347 (line in Coconut source)
            shared = spec.gePalette  #347 (line in Coconut source)
            background = spec.geBackground  #347 (line in Coconut source)
            frames = spec.geFrames  #347 (line in Coconut source)
            _coconut_where_numbers_0 = lambda wrong: [i for i, frame in enumerate(frames) if wrong(frame)]  #349 (line in Coconut source)
            _coconut_where_sized_0 = lambda n: 0 < n <= 0xFFFF  #350 (line in Coconut source)
            _coconut_where_length_0 = lambda palette: palette.x.imageWidth if (isinstance)(palette, Just) else 0  #351 (line in Coconut source)
            _coconut_where_valid_0 = lambda palette: (isinstance)(palette, Nothing) or (  #352 (line in Coconut source)
                palette.x.imageHeight == 1 and 0 < palette.x.imageWidth <= 256)  #353 (line in Coconut source)
            _coconut_where_size_of_0 = lambda palette: _coconut_where_length_0(palette) or _coconut_where_length_0(shared)  #355 (line in Coconut source)
            _coconut_where_checks_0 = [  #356 (line in Coconut source)
                (not frames, "No GIF frames"),  #357 (line in Coconut source)
                (not (_coconut_where_sized_0(width) and _coconut_where_sized_0(height)), "Invalid screen bounds"), (  #358 (line in Coconut source)
                        _coconut_where_numbers_0(lambda f: not (  #361 (line in Coconut source)
                            _coconut_where_sized_0(f.gfPixels.imageWidth) and _coconut_where_sized_0(f.gfPixels.imageHeight))),  #362 (line in Coconut source)
                    "GIF frames with invalid bounds: "),  #365 (line in Coconut source)
                    (_coconut_where_numbers_0(lambda f: not (  #368 (line in Coconut source)
                        0 <= f.gfXOffset <= width - f.gfPixels.imageWidth  #369 (line in Coconut source)
                        and 0 <= f.gfYOffset <= height - f.gfPixels.imageHeight)),  #370 (line in Coconut source)
                    "GIF frames out of screen bounds: "),  #372 (line in Coconut source)
                (not _coconut_where_valid_0(shared), "Invalid global palette size"), (  #374 (line in Coconut source)
                    _coconut_where_numbers_0(lambda f: not _coconut_where_valid_0(f.gfPalette)),  #376 (line in Coconut source)
                    "Invalid palette size in GIF frames: "),  #377 (line in Coconut source)
                    ((isinstance)(background, Just) and not background.x < _coconut_where_size_of_0(shared),  #380 (line in Coconut source)
                    "GIF background index absent from global palette"),  #381 (line in Coconut source)
                        (_coconut_where_numbers_0(lambda f: (isinstance)(f.gfTransparent, Just) and not f.gfTransparent.x < _coconut_where_size_of_0(  #385 (line in Coconut source)
                            f.gfPalette)),  #386 (line in Coconut source)
                    "GIF transparent index absent from palettes for frames: "),  #389 (line in Coconut source)
                    (_coconut_where_numbers_0(lambda f: max(f.gfPixels.imageData) >= _coconut_where_size_of_0(f.gfPalette)),  #392 (line in Coconut source)
                    "GIF image frames with color indexes missing from palette: ")]  #393 (line in Coconut source)
            _coconut_where_problems_0 = (  #396 (line in Coconut source)
                said + (str(wrong) if (_coconut.isinstance)(wrong, list) else "")  #397 (line in Coconut source)
                for wrong, said in  #398 (line in Coconut source)
                _coconut_where_checks_0 if wrong)  #399 (line in Coconut source)


            return next(_coconut_where_problems_0, None)  #348 (line in Coconut source)

        raise _coconut.NotImplementedError  #343 (line in Coconut source)
else:  #343 (line in Coconut source)
    @_coconut_match_params('1 spec', {"spec": 'GifEncode', "return": '_coconut.typing.Optional[str]'})  #343 (line in Coconut source)
    def _checked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)
        """What's wrong with what's to be written, if anything is."""  #343 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #343 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
        if not _coconut_match_check_0:  #346 (line in Coconut source)
            if _coconut_match_args_len == 1:  #346 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, GifEncode):  #346 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is GifEncode and _coconut.len(_coconut_match_temp_9) == 6 else _coconut_match_data_fields(_coconut_match_temp_9, GifEncode, 'GifEncode', 6)  #346 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #346 (line in Coconut source)
                        _coconut_match_set_name_width = _coconut_match_temp_10[0]  #346 (line in Coconut source)
                        _coconut_match_set_name_height = _coconut_match_temp_10[1]  #346 (line in Coconut source)
                        _coconut_match_set_name_shared = _coconut_match_temp_10[2]  #346 (line in Coconut source)
                        _coconut_match_set_name_background = _coconut_match_temp_10[3]  #346 (line in Coconut source)
                        _coconut_match_set_name_frames = _coconut_match_temp_10[5]  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_0 = True  #346 (line in Coconut source)
            if _coconut_match_check_0:  #346 (line in Coconut source)
                width = _coconut_match_set_name_width  #346 (line in Coconut source)
                height = _coconut_match_set_name_height  #346 (line in Coconut source)
                shared = _coconut_match_set_name_shared  #346 (line in Coconut source)
                background = _coconut_match_set_name_background  #346 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #346 (line in Coconut source)

                _coconut_where_numbers_0 = lambda wrong: [i for i, frame in enumerate(frames) if wrong(frame)]  #349 (line in Coconut source)
                _coconut_where_sized_0 = lambda n: 0 < n <= 0xFFFF  #350 (line in Coconut source)
                _coconut_where_length_0 = lambda palette: palette.x.imageWidth if (isinstance)(palette, Just) else 0  #351 (line in Coconut source)
                _coconut_where_valid_0 = lambda palette: (isinstance)(palette, Nothing) or (  #352 (line in Coconut source)
                    palette.x.imageHeight == 1 and 0 < palette.x.imageWidth <= 256)  #353 (line in Coconut source)
                _coconut_where_size_of_0 = lambda palette: _coconut_where_length_0(palette) or _coconut_where_length_0(shared)  #355 (line in Coconut source)
                _coconut_where_checks_0 = [(not frames, "No GIF frames"),  #357 (line in Coconut source)
                    (not (_coconut_where_sized_0(width) and _coconut_where_sized_0(height)), "Invalid screen bounds"), (  #358 (line in Coconut source)
                            _coconut_where_numbers_0(lambda f: not (  #361 (line in Coconut source)
                                _coconut_where_sized_0(f.gfPixels.imageWidth) and _coconut_where_sized_0(f.gfPixels.imageHeight))),  #362 (line in Coconut source)
                        "GIF frames with invalid bounds: "),  #365 (line in Coconut source)
                        (_coconut_where_numbers_0(lambda f: not (  #368 (line in Coconut source)
                            0 <= f.gfXOffset <= width - f.gfPixels.imageWidth  #369 (line in Coconut source)
                            and 0 <= f.gfYOffset <= height - f.gfPixels.imageHeight)),  #370 (line in Coconut source)
                        "GIF frames out of screen bounds: "),  #372 (line in Coconut source)
                    (not _coconut_where_valid_0(shared), "Invalid global palette size"), (  #374 (line in Coconut source)
                        _coconut_where_numbers_0(lambda f: not _coconut_where_valid_0(f.gfPalette)),  #376 (line in Coconut source)
                        "Invalid palette size in GIF frames: "),  #377 (line in Coconut source)
                        ((isinstance)(background, Just) and not background.x < _coconut_where_size_of_0(shared),  #380 (line in Coconut source)
                        "GIF background index absent from global palette"),  #381 (line in Coconut source)
                            (_coconut_where_numbers_0(lambda f: (isinstance)(f.gfTransparent, Just) and not f.gfTransparent.x < _coconut_where_size_of_0(  #385 (line in Coconut source)
                                f.gfPalette)),  #386 (line in Coconut source)
                        "GIF transparent index absent from palettes for frames: "),  #389 (line in Coconut source)
                        (_coconut_where_numbers_0(lambda f: max(f.gfPixels.imageData) >= _coconut_where_size_of_0(f.gfPalette)),  #392 (line in Coconut source)
                        "GIF image frames with color indexes missing from palette: ")]  #393 (line in Coconut source)
                _coconut_where_problems_0 = (said + (str(wrong) if (_coconut.isinstance)(wrong, list) else "")  #397 (line in Coconut source)
                    for wrong, said in  #398 (line in Coconut source)
                    _coconut_where_checks_0 if wrong)  #399 (line in Coconut source)


                return next(_coconut_where_problems_0, None)  #348 (line in Coconut source)


        if _coconut_match_check_0 is False:  #343 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)




def _table_bits(palette: Image[T.Any]) -> int:  #403 (line in Coconut source)
    return max(  #403 (line in Coconut source)
        1, (palette.imageWidth - 1).bit_length())  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_bits)  #403 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _table(palette: Image[T.Any]) -> bytes:  #408 (line in Coconut source)
    return _coconut_tail_call_of(palette.imageData.ljust)(  #408 (line in Coconut source)
        3 << _table_bits(palette), b"\0")  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #408 (line in Coconut source)


if TYPE_CHECKING:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    def _looping(looping: GifLooping) -> bytes:  #413 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #413 (line in Coconut source)
            if _coconut.isinstance(looping, LoopingNever) or _coconut.isinstance(looping, LoopingForever) or _coconut.isinstance(looping, LoopingRepeat):  #413 (line in Coconut source)
                pass  #413 (line in Coconut source)
            else:  #413 (line in Coconut source)
                _coconut.match_must_be_total(looping)  #413 (line in Coconut source)
        if _coconut.isinstance(looping, LoopingNever):  #415 (line in Coconut source)
            return b""  #415 (line in Coconut source)
        if _coconut.isinstance(looping, LoopingForever):  #416 (line in Coconut source)
            return _looping(LoopingRepeat(0))  #416 (line in Coconut source)
        if _coconut.isinstance(looping, LoopingRepeat):  #417 (line in Coconut source)
            times = looping.times  #417 (line in Coconut source)
            return b"\x21\xff\x0bNETSCAPE2.0\x03\x01" + pack(  #417 (line in Coconut source)
                "<HB", times, 0)  #418 (line in Coconut source)


        raise _coconut.NotImplementedError  #413 (line in Coconut source)
else:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    @_coconut_match_params('1 looping', {"looping": 'GifLooping', "return": 'bytes'})  #413 (line in Coconut source)
    def _looping(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #413 (line in Coconut source)

        while True:  #413 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #413 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #413 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #413 (line in Coconut source)
            if not _coconut_match_check_1:  #415 (line in Coconut source)
                if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #415 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, LoopingNever):  #415 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is LoopingNever and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, LoopingNever, 'LoopingNever', 0)  #415 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #415 (line in Coconut source)
                            if not _coconut_match_kwargs:  #415 (line in Coconut source)
                                _coconut_match_check_1 = True  #415 (line in Coconut source)
                if _coconut_match_check_1:  #415 (line in Coconut source)

                    return b""  #415 (line in Coconut source)

            if not _coconut_match_check_1:  #416 (line in Coconut source)
                if _coconut_match_args_len == 1:  #416 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #416 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, LoopingForever):  #416 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is LoopingForever and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, LoopingForever, 'LoopingForever', 0)  #416 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #416 (line in Coconut source)
                            if not _coconut_match_kwargs:  #416 (line in Coconut source)
                                _coconut_match_check_1 = True  #416 (line in Coconut source)
                if _coconut_match_check_1:  #416 (line in Coconut source)

                    try:  #416 (line in Coconut source)
                        _coconut_tre_check_0 = _looping is _coconut_recursive_func_0  #416 (line in Coconut source)
                    except _coconut.NameError:  #416 (line in Coconut source)
                        _coconut_tre_check_0 = False  #416 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #416 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (LoopingRepeat(0),), {}  #416 (line in Coconut source)
                        continue  #416 (line in Coconut source)
                    else:  #416 (line in Coconut source)
                        return _coconut_tail_call_of(_looping)(LoopingRepeat(0))  #416 (line in Coconut source)


            if not _coconut_match_check_1:  #417 (line in Coconut source)
                if _coconut_match_args_len == 1:  #417 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #417 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, LoopingRepeat):  #417 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is LoopingRepeat and _coconut.len(_coconut_match_temp_15) == 1 else _coconut_match_data_fields(_coconut_match_temp_15, LoopingRepeat, 'LoopingRepeat', 1)  #417 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #417 (line in Coconut source)
                            _coconut_match_set_name_times = _coconut_match_temp_16[0]  #417 (line in Coconut source)
                            if not _coconut_match_kwargs:  #417 (line in Coconut source)
                                _coconut_match_check_1 = True  #417 (line in Coconut source)
                if _coconut_match_check_1:  #417 (line in Coconut source)
                    times = _coconut_match_set_name_times  #417 (line in Coconut source)

                    return b"\x21\xff\x0bNETSCAPE2.0\x03\x01" + pack(  #417 (line in Coconut source)
                        "<HB", times, 0)  #418 (line in Coconut source)



            if _coconut_match_check_1 is False:  #413 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _looping', _coconut_match_args, _coconut_match_kwargs)  #413 (line in Coconut source)
            return None  #413 (line in Coconut source)

    _coconut_recursive_func_0 = _looping  #413 (line in Coconut source)



if TYPE_CHECKING:  #422 (line in Coconut source)
    def _disposal_code(method: GifDisposalMethod) -> int:  #422 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #422 (line in Coconut source)
            if _coconut.isinstance(method, DisposalAny) or _coconut.isinstance(method, DisposalDoNot) or _coconut.isinstance(method, DisposalRestoreBackground) or _coconut.isinstance(method, DisposalRestorePrevious) or _coconut.isinstance(method, DisposalUnknown):  #422 (line in Coconut source)
                pass  #422 (line in Coconut source)
            else:  #422 (line in Coconut source)
                _coconut.match_must_be_total(method)  #422 (line in Coconut source)
        if _coconut.isinstance(method, DisposalAny):  #424 (line in Coconut source)
            return 0  #424 (line in Coconut source)
        if _coconut.isinstance(method, DisposalDoNot):  #425 (line in Coconut source)
            return 1  #425 (line in Coconut source)
        if _coconut.isinstance(method, DisposalRestoreBackground):  #426 (line in Coconut source)
            return 2  #426 (line in Coconut source)
        if _coconut.isinstance(method, DisposalRestorePrevious):  #427 (line in Coconut source)
            return 3  #427 (line in Coconut source)
        if _coconut.isinstance(method, DisposalUnknown):  #428 (line in Coconut source)
            code = method.code  #428 (line in Coconut source)
            return code & 7  #428 (line in Coconut source)


        raise _coconut.NotImplementedError  #422 (line in Coconut source)
else:  #422 (line in Coconut source)
    @_coconut_match_params('1 method', {"method": 'GifDisposalMethod', "return": 'int'})  #422 (line in Coconut source)
    def _disposal_code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        if not _coconut_match_check_2:  #424 (line in Coconut source)
            if _coconut_match_args_len == 1:  #424 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #424 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, DisposalAny):  #424 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is DisposalAny and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, DisposalAny, 'DisposalAny', 0)  #424 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_2 = True  #424 (line in Coconut source)
            if _coconut_match_check_2:  #424 (line in Coconut source)

                return 0  #424 (line in Coconut source)

        if not _coconut_match_check_2:  #425 (line in Coconut source)
            if _coconut_match_args_len == 1:  #425 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #425 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, DisposalDoNot):  #425 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is DisposalDoNot and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, DisposalDoNot, 'DisposalDoNot', 0)  #425 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #425 (line in Coconut source)
                        if not _coconut_match_kwargs:  #425 (line in Coconut source)
                            _coconut_match_check_2 = True  #425 (line in Coconut source)
            if _coconut_match_check_2:  #425 (line in Coconut source)

                return 1  #425 (line in Coconut source)

        if not _coconut_match_check_2:  #426 (line in Coconut source)
            if _coconut_match_args_len == 1:  #426 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DisposalRestoreBackground):  #426 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is DisposalRestoreBackground and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, DisposalRestoreBackground, 'DisposalRestoreBackground', 0)  #426 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_2 = True  #426 (line in Coconut source)
            if _coconut_match_check_2:  #426 (line in Coconut source)

                return 2  #426 (line in Coconut source)

        if not _coconut_match_check_2:  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, DisposalRestorePrevious):  #427 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is DisposalRestorePrevious and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, DisposalRestorePrevious, 'DisposalRestorePrevious', 0)  #427 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_2 = True  #427 (line in Coconut source)
            if _coconut_match_check_2:  #427 (line in Coconut source)

                return 3  #427 (line in Coconut source)

        if not _coconut_match_check_2:  #428 (line in Coconut source)
            if _coconut_match_args_len == 1:  #428 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, DisposalUnknown):  #428 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is DisposalUnknown and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, DisposalUnknown, 'DisposalUnknown', 1)  #428 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_26[0]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_2 = True  #428 (line in Coconut source)
            if _coconut_match_check_2:  #428 (line in Coconut source)
                code = _coconut_match_set_name_code  #428 (line in Coconut source)

                return code & 7  #428 (line in Coconut source)



        if _coconut_match_check_2 is False:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _disposal_code', _coconut_match_args, _coconut_match_kwargs)  #422 (line in Coconut source)




def _written_frame(shared: Maybe[Image[T.Any]], frame: GifFrame) -> bytes:  #431 (line in Coconut source)
    img, clear = frame.gfPixels, frame.gfTransparent  #432 (line in Coconut source)
    own = frame.gfPalette.x if (isinstance)(frame.gfPalette, Just) else None  #433 (line in Coconut source)
    disposal = _disposal_code(frame.gfDisposal)  #434 (line in Coconut source)
    plain = (isinstance)(clear, Nothing) and disposal == 0 and frame.gfDelay == 0  #435 (line in Coconut source)
    index = clear.x if (isinstance)(clear, Just) else None  #436 (line in Coconut source)
    control = pack(  #437 (line in Coconut source)
        "<BBBBHBB",  #438 (line in Coconut source)
        0x21,  #439 (line in Coconut source)
        0xF9,  #440 (line in Coconut source)
        4,  #441 (line in Coconut source)
        disposal << 2 | (index is not None),  #442 (line in Coconut source)
        frame.gfDelay, (0 if index is None else index), 0)  #443 (line in Coconut source)
    key_size = max(  #447 (line in Coconut source)
        2, _table_bits(((shared.x if (isinstance)(shared, Just) else greyPalette) if own is None else own)))  #448 (line in Coconut source)
    squeezed = lzw_encode(img.imageData, key_size)  #450 (line in Coconut source)
    return b"".join([  #451 (line in Coconut source)
        b"" if plain else control,  #452 (line in Coconut source)
        pack(  #453 (line in Coconut source)
            "<BHHHH",  #454 (line in Coconut source)
            0x2C,  #455 (line in Coconut source)
            frame.gfXOffset,  #456 (line in Coconut source)
            frame.gfYOffset,  #457 (line in Coconut source)
            img.imageWidth,  #458 (line in Coconut source)
            img.imageHeight),  #459 (line in Coconut source)
        b"\0" if own is None else bytes([128 | _table_bits(own) - 1,]) + _table(own),  #461 (line in Coconut source)
        bytes([key_size,]), *(  #462 (line in Coconut source)
            bytes([len(part),]) + part  #464 (line in Coconut source)
            for part in (squeezed[i:i + 255] for i in range(0, len(squeezed), 255))),  #465 (line in Coconut source)
        b"\0"])  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_written_frame)  #431 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def encodeComplexGifImage(spec: GifEncode) -> Either[str, bytes]:  #471 (line in Coconut source)
    """
    encodeComplexGifImage :: GifEncode -> Either String ByteString
    """  #474 (line in Coconut source)
    problem = _checked(spec)  #475 (line in Coconut source)
    if problem is not None:  #476 (line in Coconut source)
        return _coconut_tail_call_of(Left)(problem)  #477 (line in Coconut source)
    shared = spec.gePalette  #478 (line in Coconut source)
    flags = (  #479 (line in Coconut source)
        128 | 7 << 4 | _table_bits(shared.x) - 1  #480 (line in Coconut source)
        if (isinstance)(shared, Just)  #481 (line in Coconut source)
        else 7 << 4 | 7)  #482 (line in Coconut source)
    background = spec.geBackground.x if (isinstance)(spec.geBackground, Just) else 0  #484 (line in Coconut source)
    return _coconut_tail_call_of(Right)(b"".join([  #485 (line in Coconut source)
        b"GIF87a" if len(spec.geFrames) == 1 else b"GIF89a",  #486 (line in Coconut source)
        pack("<HHBBB", spec.geWidth, spec.geHeight, flags, background, 0),  #487 (line in Coconut source)
        _table(shared.x) if (isinstance)(shared, Just) else b"",  #488 (line in Coconut source)
        _looping(spec.geLooping),  #489 (line in Coconut source)
        *map(_coconut_partial(_written_frame, shared), spec.geFrames),  #490 (line in Coconut source)
        b"\x3b"]))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeComplexGifImage)  #471 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def encodeGifImages(  #495 (line in Coconut source)
    looping: GifLooping,  #496 (line in Coconut source)
    frames: _coconut.typing.Sequence[(_coconut.typing.Tuple[Image[PixelRGB8], GifDelay, Image[Pixel8]])]  #497 (line in Coconut source)
    ) -> Either[str, bytes]:  #498 (line in Coconut source)
    """
    encodeGifImages :: GifLooping -> [(Palette, GifDelay, Image Pixel8)] -> Either String ByteString
    """  #501 (line in Coconut source)
    if not frames:  #502 (line in Coconut source)
        return _coconut_tail_call_of(Left)("No image in list")  #503 (line in Coconut source)
    first_palette, _, first = frames[0]  #504 (line in Coconut source)
    if any(  #505 (line in Coconut source)
        ((img.imageWidth, img.imageHeight) != (first.imageWidth, first.imageHeight)  #506 (line in Coconut source)
        for _, _, img in frames)):  #507 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Gif images have different size")  #509 (line in Coconut source)
    return _coconut_tail_call_of(encodeComplexGifImage)(GifEncode(first.imageWidth, first.imageHeight, Just(first_palette), Nothing(), looping, [  #510 (line in Coconut source)
        GifFrame(  #511 (line in Coconut source)
            0,  #512 (line in Coconut source)
            0,  #513 (line in Coconut source)
            Nothing() if palette == first_palette else Just(palette),  #514 (line in Coconut source)
            Nothing(),  #515 (line in Coconut source)
            delay,  #516 (line in Coconut source)
            DisposalAny(),  #517 (line in Coconut source)
            img)  #518 (line in Coconut source)
        for palette, delay, img in frames]))  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifImages)  #495 (line in Coconut source)


def encodeGifImage(img: Image[Pixel8]) -> bytes:  #524 (line in Coconut source)
    """
    encodeGifImage :: Image Pixel8 -> ByteString
    -- in greys
    """  #528 (line in Coconut source)
    _coconut_case_match_to_2 = encodeGifImageWithPalette(img, greyPalette)  #529 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #530 (line in Coconut source)
    if TYPE_CHECKING:  #530 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #530 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #530 (line in Coconut source)
        contents = _coconut.unmatched  #530 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #530 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #530 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #530 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_27[0]  #530 (line in Coconut source)
            _coconut_case_match_check_2 = True  #530 (line in Coconut source)
    if _coconut_case_match_check_2:  #530 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #530 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #530 (line in Coconut source)
        return contents  #531 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #532 (line in Coconut source)
        if TYPE_CHECKING:  #532 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #532 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #532 (line in Coconut source)
            problem = _coconut.unmatched  #532 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #532 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #532 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_28[0]  #532 (line in Coconut source)
                _coconut_case_match_check_2 = True  #532 (line in Coconut source)
        if _coconut_case_match_check_2:  #532 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #532 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #532 (line in Coconut source)
            raise ValueError(problem)  #533 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #529 (line in Coconut source)
        if TYPE_CHECKING:  #529 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #529 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #529 (line in Coconut source)
                _coconut.match_already_handled()  #529 (line in Coconut source)
            else:  #529 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #529 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #529 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifImage)  #524 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def encodeGifImageWithPalette(  #536 (line in Coconut source)
    img: Image[Pixel8],  #537 (line in Coconut source)
    palette: Image[PixelRGB8]  #538 (line in Coconut source)
    ) -> Either[str, bytes]:  #539 (line in Coconut source)
    """
    encodeGifImageWithPalette :: Image Pixel8 -> Palette -> Either String ByteString
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImages)(LoopingNever(), [(palette, 0, img),])  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeGifImageWithPalette)  #536 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def writeGifImage(path: str, img: Image[Pixel8]) -> IO[Unit]:  #546 (line in Coconut source)
    """
    writeGifImage :: FilePath -> Image Pixel8 -> IO ()
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, encodeGifImage(img))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifImage)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def writeGifImages(  #553 (line in Coconut source)
    path: str,  #554 (line in Coconut source)
    looping: GifLooping,  #555 (line in Coconut source)
    frames: _coconut.typing.Sequence[(_coconut.typing.Tuple[Image[PixelRGB8], GifDelay, Image[Pixel8]])]  #556 (line in Coconut source)
    ) -> Either[str, IO[Unit]]:  #557 (line in Coconut source)
    """
    writeGifImages :: FilePath -> GifLooping -> [(Palette, GifDelay, Image Pixel8)] -> Either String (IO ())
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImages(looping, frames).__fmap__)(_coconut_partial(writeFile, path))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifImages)  #553 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def writeGifImageWithPalette(  #564 (line in Coconut source)
    path: str,  #565 (line in Coconut source)
    img: Image[Pixel8],  #566 (line in Coconut source)
    palette: Image[PixelRGB8]  #567 (line in Coconut source)
    ) -> Either[str, IO[Unit]]:  #568 (line in Coconut source)
    """
    writeGifImageWithPalette :: FilePath -> Image Pixel8 -> Palette -> Either String (IO ())
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(encodeGifImageWithPalette(img, palette).__fmap__)(_coconut_partial(writeFile, path))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeGifImageWithPalette)  #564 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def writeComplexGifImage(path: str, spec: GifEncode) -> Either[str, IO[Unit]]:  #575 (line in Coconut source)
    """
    writeComplexGifImage :: FilePath -> GifEncode -> Either String (IO ())
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(encodeComplexGifImage(spec).__fmap__)(_coconut_partial(writeFile, path))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeComplexGifImage)  #575 (line in Coconut source)


__all__ = [  #582 (line in Coconut source)
    "GifDelay",  #583 (line in Coconut source)
    "DisposalAny",  #584 (line in Coconut source)
    "DisposalDoNot",  #585 (line in Coconut source)
    "DisposalRestoreBackground",  #586 (line in Coconut source)
    "DisposalRestorePrevious",  #587 (line in Coconut source)
    "DisposalUnknown",  #588 (line in Coconut source)
    "LoopingNever",  #589 (line in Coconut source)
    "LoopingForever",  #590 (line in Coconut source)
    "LoopingRepeat",  #591 (line in Coconut source)
    "GifDisposalMethod",  #592 (line in Coconut source)
    "GifLooping",  #593 (line in Coconut source)
    "GifFrame",  #594 (line in Coconut source)
    "GifEncode",  #595 (line in Coconut source)
    "decodeGif",  #596 (line in Coconut source)
    "decodeGifWithMetadata",  #597 (line in Coconut source)
    "decodeGifWithPaletteAndMetadata",  #598 (line in Coconut source)
    "decodeGifImages",  #599 (line in Coconut source)
    "getDelaysGifImages",  #600 (line in Coconut source)
    "encodeComplexGifImage",  #601 (line in Coconut source)
    "encodeGifImages",  #602 (line in Coconut source)
    "encodeGifImage",  #603 (line in Coconut source)
    "encodeGifImageWithPalette",  #604 (line in Coconut source)
    "writeGifImage",  #605 (line in Coconut source)
    "writeGifImages",  #606 (line in Coconut source)
    "writeGifImageWithPalette",  #607 (line in Coconut source)
    "writeComplexGifImage"]  #608 (line in Coconut source)
