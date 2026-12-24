#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd31f5c96

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Codec/Compression/Zlib/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Compression.Zlib.Internal (from the zlib package): what
Codec.Compression.GZip, .Zlib, and .Zlib.Raw share.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import zlib as _zlib  #6 (line in Coconut source)

from prelude.base.deriving import Bounded  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Enum  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)


class _coconut_union_Format(_coconut.union_base):  #12 (line in Coconut source)
    """
    data Format = GZip | Zlib | Raw | GZipOrZlib
    """  #15 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[GZip], _coconut.typing.Type[Zlib], _coconut.typing.Type[Raw], _coconut.typing.Type[GZipOrZlib]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Format]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('GZip', 'Zlib', 'Raw', 'GZipOrZlib')  #12 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Format'))(_coconut_union_Format)  #12 (line in Coconut source)
class GZip(_coconut_union_Format, _coconut.collections.namedtuple("GZip", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

class Zlib(_coconut_union_Format, _coconut.collections.namedtuple("Zlib", ()), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ()  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

class Raw(_coconut_union_Format, _coconut.collections.namedtuple("Raw", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class GZipOrZlib(_coconut_union_Format, _coconut.collections.namedtuple("GZipOrZlib", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)



#: gzipFormat, zlibFormat, rawFormat, gzipOrZlibFormat :: Format
if TYPE_CHECKING:  #12 (line in Coconut source)
    Format = GZip | Zlib | Raw | GZipOrZlib  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_Format.__union_variants__ = (GZip, Zlib, Raw, GZipOrZlib)  #12 (line in Coconut source)
    _coconut_union_Format.__union__ = _coconut_union_Format  #12 (line in Coconut source)
    Format = _coconut_union_Format  #12 (line in Coconut source)

gzipFormat: Format = GZip()  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
zlibFormat: Format = Zlib()  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
rawFormat: Format = Raw()  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)
gzipOrZlibFormat: Format = GZipOrZlib()  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)


# Parameters:


class CompressionLevel(_coconut.typing.NamedTuple("CompressionLevel", [("level", 'int')])):  #32 (line in Coconut source)
    """
    newtype CompressionLevel = CompressionLevel Int
    -- see compressionLevel
    """  #36 (line in Coconut source)


#: defaultCompression, noCompression, bestSpeed, bestCompression :: CompressionLevel
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('level',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        level: int  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level',))  #32 (line in Coconut source)

defaultCompression: CompressionLevel = CompressionLevel(6)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
noCompression: CompressionLevel = CompressionLevel(0)  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
bestSpeed: CompressionLevel = CompressionLevel(1)  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
bestCompression: CompressionLevel = CompressionLevel(9)  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def compressionLevel(n: int) -> CompressionLevel:  #46 (line in Coconut source)
    """
    compressionLevel :: Int -> CompressionLevel
    -- from 0 (none) to 9 (the most)
    """  #50 (line in Coconut source)
    if 0 <= n <= 9:  #51 (line in Coconut source)
        return CompressionLevel(n)  #51 (line in Coconut source)
    return _coconut_tail_call_of(error)("CompressionLevel must be in the range 0..9")  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compressionLevel)  #46 (line in Coconut source)


class Method(_coconut.collections.namedtuple("Method", ())):  #54 (line in Coconut source)
    """
    data Method = Deflated
    """  #57 (line in Coconut source)


#: deflateMethod :: Method
#: -- the only one
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

deflateMethod: Method = Method()  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


class WindowBits(_coconut.typing.NamedTuple("WindowBits", [("bits", 'int')])):  #65 (line in Coconut source)
    """
    newtype WindowBits = WindowBits Int
    -- see windowBits
    """  #69 (line in Coconut source)


#: defaultWindowBits :: WindowBits
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('bits',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        bits: int  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bits,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bits',))  #65 (line in Coconut source)

defaultWindowBits: WindowBits = WindowBits(15)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def windowBits(n: int) -> WindowBits:  #76 (line in Coconut source)
    """
    windowBits :: Int -> WindowBits
    -- how far back to look for repetition, 2**n bytes, with n from 9 to 15.
    --  Decompressing takes at least as many as compressing did.
    """  #81 (line in Coconut source)
    if 9 <= n <= 15:  #82 (line in Coconut source)
        return WindowBits(n)  #82 (line in Coconut source)
    return _coconut_tail_call_of(error)("WindowBits must be in the range 9..15")  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(windowBits)  #76 (line in Coconut source)


class MemoryLevel(_coconut.typing.NamedTuple("MemoryLevel", [("level", 'int')])):  #85 (line in Coconut source)
    """
    newtype MemoryLevel = MemoryLevel Int
    -- see memoryLevel
    """  #89 (line in Coconut source)


#: defaultMemoryLevel, minMemoryLevel, maxMemoryLevel :: MemoryLevel
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('level',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        level: int  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level',))  #85 (line in Coconut source)

defaultMemoryLevel: MemoryLevel = MemoryLevel(8)  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
minMemoryLevel: MemoryLevel = MemoryLevel(1)  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
maxMemoryLevel: MemoryLevel = MemoryLevel(9)  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def memoryLevel(n: int) -> MemoryLevel:  #98 (line in Coconut source)
    """
    memoryLevel :: Int -> MemoryLevel
    -- from 1 (slow, and compresses less) to 9 (fast)
    """  #102 (line in Coconut source)
    if 1 <= n <= 9:  #103 (line in Coconut source)
        return MemoryLevel(n)  #103 (line in Coconut source)
    return _coconut_tail_call_of(error)("MemoryLevel must be in the range 1..9")  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memoryLevel)  #98 (line in Coconut source)


@deriving(Ord, Enum, Bounded)  #106 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('CompressionStrategy'))  #107 (line in Coconut source)
class _coconut_union_CompressionStrategy(_coconut.union_base):  #107 (line in Coconut source)
    """
    data CompressionStrategy = DefaultStrategy | Filtered | HuffmanOnly | RLE | Fixed
    """  #110 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DefaultStrategy], _coconut.typing.Type[Filtered], _coconut.typing.Type[HuffmanOnly], _coconut.typing.Type[RLE], _coconut.typing.Type[Fixed]], ...]]'  #107 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompressionStrategy]]'  #107 (line in Coconut source)
    else:  #107 (line in Coconut source)
        _coconut_union_variants = ('DefaultStrategy', 'Filtered', 'HuffmanOnly', 'RLE', 'Fixed')  #107 (line in Coconut source)
class DefaultStrategy(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("DefaultStrategy", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class Filtered(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("Filtered", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)

class HuffmanOnly(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("HuffmanOnly", ()), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ()  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)

class RLE(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("RLE", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)

class Fixed(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("Fixed", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)



#: defaultStrategy, filteredStrategy, huffmanOnlyStrategy, rleStrategy, fixedStrategy :: CompressionStrategy
#: -- filteredStrategy is for small, somewhat random values, rleStrategy for
#: --  images, and fixedStrategy for very short data
if TYPE_CHECKING:  #107 (line in Coconut source)
    CompressionStrategy = DefaultStrategy | Filtered | HuffmanOnly | RLE | Fixed  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    _coconut_union_CompressionStrategy.__union_variants__ = (DefaultStrategy, Filtered, HuffmanOnly, RLE, Fixed)  #107 (line in Coconut source)
    _coconut_union_CompressionStrategy.__union__ = _coconut_union_CompressionStrategy  #107 (line in Coconut source)
    CompressionStrategy = _coconut_union_CompressionStrategy  #107 (line in Coconut source)

defaultStrategy: CompressionStrategy = DefaultStrategy()  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
filteredStrategy: CompressionStrategy = Filtered()  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
huffmanOnlyStrategy: CompressionStrategy = HuffmanOnly()  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
rleStrategy: CompressionStrategy = RLE()  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)
fixedStrategy: CompressionStrategy = Fixed()  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


class CompressParams(_coconut.typing.NamedTuple("CompressParams", [("compressLevel", 'CompressionLevel'), ("compressMethod", 'Method'), ("compressWindowBits", 'WindowBits'), ("compressMemoryLevel", 'MemoryLevel'), ("compressStrategy", 'CompressionStrategy'), ("compressBufferSize", 'int'), ("compressDictionary", 'Maybe[bytes]')])):  #128 (line in Coconut source)
    """
    data CompressParams = CompressParams {
        compressLevel :: CompressionLevel, compressMethod :: Method, compressWindowBits :: WindowBits,
        compressMemoryLevel :: MemoryLevel, compressStrategy :: CompressionStrategy, compressBufferSize :: Int,
        compressDictionary :: Maybe ByteString
    }
    -- compressBufferSize does nothing here
    """  #144 (line in Coconut source)


#: defaultCompressParams :: CompressParams
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('compressLevel', 'compressMethod', 'compressWindowBits', 'compressMemoryLevel', 'compressStrategy', 'compressBufferSize', 'compressDictionary')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        compressLevel: CompressionLevel  #128 (line in Coconut source)
        compressMethod: Method  #128 (line in Coconut source)
        compressWindowBits: WindowBits  #128 (line in Coconut source)
        compressMemoryLevel: MemoryLevel  #128 (line in Coconut source)
        compressStrategy: CompressionStrategy  #128 (line in Coconut source)
        compressBufferSize: int  #128 (line in Coconut source)
        compressDictionary: Maybe[bytes]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compressLevel, compressMethod, compressWindowBits, compressMemoryLevel, compressStrategy, compressBufferSize, compressDictionary,) = _coconut.data_field_getters(7)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    def __new__(cls,  #128 (line in Coconut source)
        compressLevel: CompressionLevel=defaultCompression,  #129 (line in Coconut source)
        compressMethod: Method=deflateMethod,  #130 (line in Coconut source)
        compressWindowBits: WindowBits=defaultWindowBits,  #131 (line in Coconut source)
        compressMemoryLevel: MemoryLevel=defaultMemoryLevel,  #132 (line in Coconut source)
        compressStrategy: CompressionStrategy=defaultStrategy,  #133 (line in Coconut source)
        compressBufferSize: int=16 * 1024,  #134 (line in Coconut source)
        compressDictionary: Maybe[bytes]=nothing):  #135 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (compressLevel, compressMethod, compressWindowBits, compressMemoryLevel, compressStrategy, compressBufferSize, compressDictionary))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #128 (line in Coconut source)
        _field_defaults = {"compressLevel": __new__.__defaults__[0], "compressMethod": __new__.__defaults__[1], "compressWindowBits": __new__.__defaults__[2], "compressMemoryLevel": __new__.__defaults__[3], "compressStrategy": __new__.__defaults__[4], "compressBufferSize": __new__.__defaults__[5], "compressDictionary": __new__.__defaults__[6]}  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compressLevel', 'compressMethod', 'compressWindowBits', 'compressMemoryLevel', 'compressStrategy', 'compressBufferSize', 'compressDictionary'))  #128 (line in Coconut source)

defaultCompressParams: CompressParams = CompressParams()  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)


class DecompressParams(_coconut.typing.NamedTuple("DecompressParams", [("decompressWindowBits", 'WindowBits'), ("decompressBufferSize", 'int'), ("decompressDictionary", 'Maybe[bytes]'), ("decompressAllMembers", 'bool')])):  #151 (line in Coconut source)
    """
    data DecompressParams = DecompressParams {
        decompressWindowBits :: WindowBits, decompressBufferSize :: Int,
        decompressDictionary :: Maybe ByteString, decompressAllMembers :: Bool
    }
    -- decompressAllMembers is for gzip files made by joining several together
    """  #163 (line in Coconut source)


#: defaultDecompressParams :: DecompressParams
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('decompressWindowBits', 'decompressBufferSize', 'decompressDictionary', 'decompressAllMembers')  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        decompressWindowBits: WindowBits  #151 (line in Coconut source)
        decompressBufferSize: int  #151 (line in Coconut source)
        decompressDictionary: Maybe[bytes]  #151 (line in Coconut source)
        decompressAllMembers: bool  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decompressWindowBits, decompressBufferSize, decompressDictionary, decompressAllMembers,) = _coconut.data_field_getters(4)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    def __new__(cls,  #151 (line in Coconut source)
        decompressWindowBits: WindowBits=defaultWindowBits,  #152 (line in Coconut source)
        decompressBufferSize: int=32 * 1024,  #153 (line in Coconut source)
        decompressDictionary: Maybe[bytes]=nothing,  #154 (line in Coconut source)
        decompressAllMembers: bool=True):  #155 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decompressWindowBits, decompressBufferSize, decompressDictionary, decompressAllMembers))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #151 (line in Coconut source)
        _field_defaults = {"decompressWindowBits": __new__.__defaults__[0], "decompressBufferSize": __new__.__defaults__[1], "decompressDictionary": __new__.__defaults__[2], "decompressAllMembers": __new__.__defaults__[3]}  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decompressWindowBits', 'decompressBufferSize', 'decompressDictionary', 'decompressAllMembers'))  #151 (line in Coconut source)

defaultDecompressParams: DecompressParams = DecompressParams()  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


# Errors:


class DecompressError(Exception):  #173 (line in Coconut source)
    """
    data DecompressError = TruncatedInput | DictionaryRequired | DictionaryMismatch | DataFormatError String
    """  #176 (line in Coconut source)
    _problem = ""  #177 (line in Coconut source)

    def __str__(self) -> str:  #179 (line in Coconut source)
        return f"Codec.Compression.Zlib: {self._problem}"  #179 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #179 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #179 (line in Coconut source)

class TruncatedInput(DecompressError):  #182 (line in Coconut source)
    """TruncatedInput :: DecompressError"""  #183 (line in Coconut source)
    _problem = "premature end of compressed data stream"  #184 (line in Coconut source)


class DictionaryRequired(DecompressError):  #187 (line in Coconut source)
    """DictionaryRequired :: DecompressError"""  #188 (line in Coconut source)
    _problem = "compressed data stream requires custom dictionary"  #189 (line in Coconut source)


class DictionaryMismatch(DecompressError):  #192 (line in Coconut source)
    """DictionaryMismatch :: DecompressError"""  #193 (line in Coconut source)
    _problem = "given dictionary does not match the expected one"  #194 (line in Coconut source)


class DataFormatError(DecompressError):  #197 (line in Coconut source)
    """DataFormatError :: String -> DecompressError"""  #198 (line in Coconut source)

    def __str__(self) -> str:  #200 (line in Coconut source)
        return (f"Codec.Compression.Zlib: compressed data stream format error ({self.args[0]})")  #201 (line in Coconut source)


# Compressing and decompressing:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #200 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #200 (line in Coconut source)

if TYPE_CHECKING:  #208 (line in Coconut source)
    def _wbits(chosen: Format, bits: WindowBits) -> int:  #208 (line in Coconut source)
        """How zlib is told what the format is."""  #208 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #208 (line in Coconut source)
            if _coconut.isinstance(chosen, GZip):  #208 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #208 (line in Coconut source)
                    pass  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #208 (line in Coconut source)
            elif _coconut.isinstance(chosen, Zlib):  #208 (line in Coconut source)
                _coconut.match_unhandled(chosen)  #208 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #208 (line in Coconut source)
                    pass  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #208 (line in Coconut source)
            elif _coconut.isinstance(chosen, Raw):  #208 (line in Coconut source)
                _coconut.match_unhandled(chosen)  #208 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #208 (line in Coconut source)
                    pass  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #208 (line in Coconut source)
            elif _coconut.isinstance(chosen, GZipOrZlib):  #208 (line in Coconut source)
                _coconut.match_unhandled(chosen)  #208 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #208 (line in Coconut source)
                    pass  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                _coconut.match_must_be_total(chosen)  #208 (line in Coconut source)
        if _coconut.isinstance(chosen, GZip) and _coconut.isinstance(bits, WindowBits):  #211 (line in Coconut source)
            _coconut_case_n_0 = bits.bits  #211 (line in Coconut source)
            return _coconut_case_n_0 + 16  #211 (line in Coconut source)
        if _coconut.isinstance(chosen, Zlib) and _coconut.isinstance(bits, WindowBits):  #212 (line in Coconut source)
            _coconut_case_n_1 = bits.bits  #212 (line in Coconut source)
            return _coconut_case_n_1  #212 (line in Coconut source)
        if _coconut.isinstance(chosen, Raw) and _coconut.isinstance(bits, WindowBits):  #213 (line in Coconut source)
            _coconut_case_n_2 = bits.bits  #213 (line in Coconut source)
            return -_coconut_case_n_2  #213 (line in Coconut source)
        if _coconut.isinstance(chosen, GZipOrZlib) and _coconut.isinstance(bits, WindowBits):  #214 (line in Coconut source)
            _coconut_case_n_3 = bits.bits  #214 (line in Coconut source)
            return _coconut_case_n_3 + 32  #214 (line in Coconut source)


        raise _coconut.NotImplementedError  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    @_coconut_match_params('2 chosen, bits', {"chosen": 'Format', "bits": 'WindowBits', "return": 'int'})  #208 (line in Coconut source)
    def _wbits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
        """How zlib is told what the format is."""  #208 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        if not _coconut_match_check_0:  #211 (line in Coconut source)
            if _coconut_match_args_len == 2:  #211 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #211 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, GZip)) and (_coconut.isinstance(_coconut_match_temp_1, WindowBits)):  #211 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is GZip and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, GZip, 'GZip', 0)  #211 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is WindowBits and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, WindowBits, 'WindowBits', 1)  #211 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #211 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                n = _coconut_match_set_name_n  #211 (line in Coconut source)

                return n + 16  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            if _coconut_match_args_len == 2:  #212 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #212 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_4, Zlib)) and (_coconut.isinstance(_coconut_match_temp_5, WindowBits)):  #212 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Zlib and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, Zlib, 'Zlib', 0)  #212 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is WindowBits and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, WindowBits, 'WindowBits', 1)  #212 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #212 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[0]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                n = _coconut_match_set_name_n  #212 (line in Coconut source)

                return n  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            if _coconut_match_args_len == 2:  #213 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #213 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, Raw)) and (_coconut.isinstance(_coconut_match_temp_9, WindowBits)):  #213 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Raw and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, Raw, 'Raw', 0)  #213 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is WindowBits and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, WindowBits, 'WindowBits', 1)  #213 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #213 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)
                n = _coconut_match_set_name_n  #213 (line in Coconut source)

                return -n  #213 (line in Coconut source)

        if not _coconut_match_check_0:  #214 (line in Coconut source)
            if _coconut_match_args_len == 2:  #214 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #214 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, GZipOrZlib)) and (_coconut.isinstance(_coconut_match_temp_13, WindowBits)):  #214 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is GZipOrZlib and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, GZipOrZlib, 'GZipOrZlib', 0)  #214 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is WindowBits and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, WindowBits, 'WindowBits', 1)  #214 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #214 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_15[0]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                n = _coconut_match_set_name_n  #214 (line in Coconut source)

                return n + 32  #214 (line in Coconut source)



        if _coconut_match_check_0 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wbits:', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




if TYPE_CHECKING:  #217 (line in Coconut source)
    def _strategy(strategy: CompressionStrategy) -> int:  #217 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #217 (line in Coconut source)
            if _coconut.isinstance(strategy, DefaultStrategy) or _coconut.isinstance(strategy, Filtered) or _coconut.isinstance(strategy, HuffmanOnly) or _coconut.isinstance(strategy, RLE) or _coconut.isinstance(strategy, Fixed):  #217 (line in Coconut source)
                pass  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                _coconut.match_must_be_total(strategy)  #217 (line in Coconut source)
        if _coconut.isinstance(strategy, DefaultStrategy):  #219 (line in Coconut source)
            return _zlib.Z_DEFAULT_STRATEGY  #219 (line in Coconut source)
        if _coconut.isinstance(strategy, Filtered):  #220 (line in Coconut source)
            return _zlib.Z_FILTERED  #220 (line in Coconut source)
        if _coconut.isinstance(strategy, HuffmanOnly):  #221 (line in Coconut source)
            return _zlib.Z_HUFFMAN_ONLY  #221 (line in Coconut source)
        if _coconut.isinstance(strategy, RLE):  #222 (line in Coconut source)
            return 3  #222 (line in Coconut source)
        if _coconut.isinstance(strategy, Fixed):  #223 (line in Coconut source)
            return 4  #223 (line in Coconut source)


        raise _coconut.NotImplementedError  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    @_coconut_match_params('1 strategy', {"strategy": 'CompressionStrategy', "return": 'int'})  #217 (line in Coconut source)
    def _strategy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #217 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
        if not _coconut_match_check_1:  #219 (line in Coconut source)
            if _coconut_match_args_len == 1:  #219 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, DefaultStrategy):  #219 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, DefaultStrategy, 'DefaultStrategy', 0)  #219 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)

                return _zlib.Z_DEFAULT_STRATEGY  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Filtered):  #220 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Filtered, 'Filtered', 0)  #220 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_1 = True  #220 (line in Coconut source)
            if _coconut_match_check_1:  #220 (line in Coconut source)

                return _zlib.Z_FILTERED  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, HuffmanOnly):  #221 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, HuffmanOnly, 'HuffmanOnly', 0)  #221 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)

                return _zlib.Z_HUFFMAN_ONLY  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, RLE):  #222 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, RLE, 'RLE', 0)  #222 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)

                return 3  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Fixed):  #223 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, Fixed, 'Fixed', 0)  #223 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)

                return 4  #223 (line in Coconut source)



        if _coconut_match_check_1 is False:  #217 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strategy:', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)




def compress(chosen: Format, params: CompressParams, contents: bytes) -> bytes:  #226 (line in Coconut source)
    """
    compress :: Format -> CompressParams -> ByteString -> ByteString
    """  #229 (line in Coconut source)
# (gzip has no dictionaries)
    dictionary = (  #231 (line in Coconut source)
        maybe({}, lambda given: {"zdict": given}, params.compressDictionary) if chosen not in (GZip(), GZipOrZlib()) else {})  #232 (line in Coconut source)
    compressor = _zlib.compressobj(  #234 (line in Coconut source)
        params.compressLevel.level, _zlib.DEFLATED, _wbits(chosen, params.compressWindowBits),  #235 (line in Coconut source)
        params.compressMemoryLevel.level, _strategy(params.compressStrategy), **dictionary)  #236 (line in Coconut source)
    return compressor.compress(contents) + compressor.flush()  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compress)  #226 (line in Coconut source)


def decompress(chosen: Format, params: DecompressParams, contents: bytes) -> bytes:  #241 (line in Coconut source)
    """
    decompress :: Format -> DecompressParams -> ByteString -> ByteString
    -- throws a DecompressError if it can't
    """  #245 (line in Coconut source)
    return b"".join(_members(chosen, params, contents))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompress)  #241 (line in Coconut source)


def _members(chosen: Format, params: DecompressParams, contents: bytes) -> _coconut.typing.Iterable[bytes]:  #249 (line in Coconut source)
    """What each of the files that were joined together has in it."""  #250 (line in Coconut source)
    decompressor = _zlib.decompressobj(_wbits(chosen, params.decompressWindowBits), **maybe(  #251 (line in Coconut source)
        {}, lambda given: {"zdict": given}, params.decompressDictionary if chosen in (Zlib(), Raw()) else nothing))  #252 (line in Coconut source)
    attempt = safe_call(decompressor.decompress, contents)  #254 (line in Coconut source)
    result, left = attempt.result, decompressor.unused_data  #255 (line in Coconut source)
    if result is None:  #256 (line in Coconut source)
        raise _explained(str(attempt.error)) from attempt.error  #257 (line in Coconut source)
    elif not decompressor.eof:  #258 (line in Coconut source)
        raise TruncatedInput()  #259 (line in Coconut source)
# (after a gzip file, whatever isn't another one is ignored)
    has_more = params.decompressAllMembers and chosen in (GZip(), GZipOrZlib()) and left.startswith(b"\x1f\x8b")  #261 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: result,)), lambda: (_members(chosen, params, left) if has_more else ()))))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_members)  #249 (line in Coconut source)


def _explained(problem: str) -> DecompressError:  #265 (line in Coconut source)
    """zlib's error as one of ours, such as "Error -3 while decompressing data: incorrect header check"."""  #266 (line in Coconut source)
    return DictionaryRequired() if problem.startswith("Error 2 ") else (  #267 (line in Coconut source)
        DictionaryMismatch() if "zdict" in problem else DataFormatError(problem.split(": ")[-1]))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explained)  #265 (line in Coconut source)


__all__ = [  #272 (line in Coconut source)
    "Format",  #273 (line in Coconut source)
    "gzipFormat",  #274 (line in Coconut source)
    "zlibFormat",  #275 (line in Coconut source)
    "rawFormat",  #276 (line in Coconut source)
    "gzipOrZlibFormat",  #277 (line in Coconut source)
    "CompressionLevel",  #278 (line in Coconut source)
    "defaultCompression",  #279 (line in Coconut source)
    "noCompression",  #280 (line in Coconut source)
    "bestSpeed",  #281 (line in Coconut source)
    "bestCompression",  #282 (line in Coconut source)
    "compressionLevel",  #283 (line in Coconut source)
    "Method",  #284 (line in Coconut source)
    "deflateMethod",  #285 (line in Coconut source)
    "WindowBits",  #286 (line in Coconut source)
    "defaultWindowBits",  #287 (line in Coconut source)
    "windowBits",  #288 (line in Coconut source)
    "MemoryLevel",  #289 (line in Coconut source)
    "defaultMemoryLevel",  #290 (line in Coconut source)
    "minMemoryLevel",  #291 (line in Coconut source)
    "maxMemoryLevel",  #292 (line in Coconut source)
    "memoryLevel",  #293 (line in Coconut source)
    "CompressionStrategy",  #294 (line in Coconut source)
    "defaultStrategy",  #295 (line in Coconut source)
    "filteredStrategy",  #296 (line in Coconut source)
    "huffmanOnlyStrategy",  #297 (line in Coconut source)
    "rleStrategy",  #298 (line in Coconut source)
    "fixedStrategy",  #299 (line in Coconut source)
    "CompressParams",  #300 (line in Coconut source)
    "defaultCompressParams",  #301 (line in Coconut source)
    "DecompressParams",  #302 (line in Coconut source)
    "defaultDecompressParams",  #303 (line in Coconut source)
    "DecompressError",  #304 (line in Coconut source)
    "TruncatedInput",  #305 (line in Coconut source)
    "DictionaryRequired",  #306 (line in Coconut source)
    "DictionaryMismatch",  #307 (line in Coconut source)
    "DataFormatError",  #308 (line in Coconut source)
    "compress",  #309 (line in Coconut source)
    "decompress",  #310 (line in Coconut source)
    "GZip",  #311 (line in Coconut source)
    "Zlib",  #312 (line in Coconut source)
    "Raw",  #313 (line in Coconut source)
    "GZipOrZlib",  #314 (line in Coconut source)
    "DefaultStrategy",  #315 (line in Coconut source)
    "Filtered",  #316 (line in Coconut source)
    "HuffmanOnly",  #317 (line in Coconut source)
    "RLE",  #318 (line in Coconut source)
    "Fixed"]  #319 (line in Coconut source)
