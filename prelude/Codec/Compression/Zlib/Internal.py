#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21433d02

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
if not TYPE_CHECKING: _coconut_union_Format = _coconut.class_named(_coconut_py_str('Format'))(_coconut_union_Format)  #12 (line in Coconut source)
class GZip(_coconut_union_Format, _coconut.collections.namedtuple("GZip", ()), _coconut.union_variant):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ()  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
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


class CompressionLevel(_coconut.NamedTuple("CompressionLevel", [("level", 'int')])):  #32 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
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
    if 0 <= n <= 9:  #53 (line in Coconut source)
        return CompressionLevel(n)  #52 (line in Coconut source)
    return _coconut_tail_call_of(error)("CompressionLevel must be in the range 0..9")  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compressionLevel)  #46 (line in Coconut source)


class Method(_coconut.collections.namedtuple("Method", ())):  #58 (line in Coconut source)
    """
    data Method = Deflated
    """  #61 (line in Coconut source)


    #: deflateMethod :: Method
    #: -- the only one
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

deflateMethod: Method = Method()  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


class WindowBits(_coconut.NamedTuple("WindowBits", [("bits", 'int')])):  #69 (line in Coconut source)
    """
    newtype WindowBits = WindowBits Int
    -- see windowBits
    """  #73 (line in Coconut source)


    #: defaultWindowBits :: WindowBits
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('bits',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        bits: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bits,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bits',))  #69 (line in Coconut source)

defaultWindowBits: WindowBits = WindowBits(15)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def windowBits(n: int) -> WindowBits:  #80 (line in Coconut source)
    """
    windowBits :: Int -> WindowBits
    -- how far back to look for repetition, 2**n bytes, with n from 9 to 15.
    --  Decompressing takes at least as many as compressing did.
    """  #85 (line in Coconut source)
    if 9 <= n <= 15:  #86 (line in Coconut source)
        return WindowBits(n)  #86 (line in Coconut source)
    return _coconut_tail_call_of(error)("WindowBits must be in the range 9..15")  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(windowBits)  #80 (line in Coconut source)


class MemoryLevel(_coconut.NamedTuple("MemoryLevel", [("level", 'int')])):  #89 (line in Coconut source)
    """
    newtype MemoryLevel = MemoryLevel Int
    -- see memoryLevel
    """  #93 (line in Coconut source)


    #: defaultMemoryLevel, minMemoryLevel, maxMemoryLevel :: MemoryLevel
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('level',)  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        level: int  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level',))  #89 (line in Coconut source)

defaultMemoryLevel: MemoryLevel = MemoryLevel(8)  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
minMemoryLevel: MemoryLevel = MemoryLevel(1)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
maxMemoryLevel: MemoryLevel = MemoryLevel(9)  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def memoryLevel(n: int) -> MemoryLevel:  #102 (line in Coconut source)
    """
    memoryLevel :: Int -> MemoryLevel
    -- from 1 (slow, and compresses less) to 9 (fast)
    """  #106 (line in Coconut source)
    if 1 <= n <= 9:  #107 (line in Coconut source)
        return MemoryLevel(n)  #107 (line in Coconut source)
    return _coconut_tail_call_of(error)("MemoryLevel must be in the range 1..9")  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memoryLevel)  #102 (line in Coconut source)


@deriving(Ord, Enum, Bounded)  #110 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('CompressionStrategy'))  #111 (line in Coconut source)
class _coconut_union_CompressionStrategy(_coconut.union_base):  #111 (line in Coconut source)
    """
    data CompressionStrategy = DefaultStrategy | Filtered | HuffmanOnly | RLE | Fixed
    """  #114 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DefaultStrategy], _coconut.typing.Type[Filtered], _coconut.typing.Type[HuffmanOnly], _coconut.typing.Type[RLE], _coconut.typing.Type[Fixed]], ...]]'  #111 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompressionStrategy]]'  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        _coconut_union_variants = ('DefaultStrategy', 'Filtered', 'HuffmanOnly', 'RLE', 'Fixed')  #111 (line in Coconut source)
class DefaultStrategy(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("DefaultStrategy", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)

class Filtered(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("Filtered", ()), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ()  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)

class HuffmanOnly(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("HuffmanOnly", ()), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ()  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)

class RLE(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("RLE", ()), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ()  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)

class Fixed(_coconut_union_CompressionStrategy, _coconut.collections.namedtuple("Fixed", ()), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ()  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)



#: defaultStrategy, filteredStrategy, huffmanOnlyStrategy, rleStrategy, fixedStrategy :: CompressionStrategy
#: -- filteredStrategy is for small, somewhat random values, rleStrategy for
#: --  images, and fixedStrategy for very short data
if TYPE_CHECKING:  #111 (line in Coconut source)
    CompressionStrategy = DefaultStrategy | Filtered | HuffmanOnly | RLE | Fixed  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _coconut_union_CompressionStrategy.__union_variants__ = (DefaultStrategy, Filtered, HuffmanOnly, RLE, Fixed)  #111 (line in Coconut source)
    _coconut_union_CompressionStrategy.__union__ = _coconut_union_CompressionStrategy  #111 (line in Coconut source)
    CompressionStrategy = _coconut_union_CompressionStrategy  #111 (line in Coconut source)

defaultStrategy: CompressionStrategy = DefaultStrategy()  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
filteredStrategy: CompressionStrategy = Filtered()  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
huffmanOnlyStrategy: CompressionStrategy = HuffmanOnly()  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
rleStrategy: CompressionStrategy = RLE()  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
fixedStrategy: CompressionStrategy = Fixed()  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


class CompressParams(_coconut.NamedTuple("CompressParams", [("compressLevel", 'CompressionLevel'), ("compressMethod", 'Method'), ("compressWindowBits", 'WindowBits'), ("compressMemoryLevel", 'MemoryLevel'), ("compressStrategy", 'CompressionStrategy'), ("compressBufferSize", 'int'), ("compressDictionary", 'Maybe[bytes]')])):  #132 (line in Coconut source)
    """
    data CompressParams = CompressParams {
        compressLevel :: CompressionLevel, compressMethod :: Method, compressWindowBits :: WindowBits,
        compressMemoryLevel :: MemoryLevel, compressStrategy :: CompressionStrategy, compressBufferSize :: Int,
        compressDictionary :: Maybe ByteString
    }
    -- compressBufferSize does nothing here
    """  #148 (line in Coconut source)


    #: defaultCompressParams :: CompressParams
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('compressLevel', 'compressMethod', 'compressWindowBits', 'compressMemoryLevel', 'compressStrategy', 'compressBufferSize', 'compressDictionary')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        compressLevel: CompressionLevel  #132 (line in Coconut source)
        compressMethod: Method  #132 (line in Coconut source)
        compressWindowBits: WindowBits  #132 (line in Coconut source)
        compressMemoryLevel: MemoryLevel  #132 (line in Coconut source)
        compressStrategy: CompressionStrategy  #132 (line in Coconut source)
        compressBufferSize: int  #132 (line in Coconut source)
        compressDictionary: Maybe[bytes]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compressLevel, compressMethod, compressWindowBits, compressMemoryLevel, compressStrategy, compressBufferSize, compressDictionary,) = _coconut.data_field_getters(7)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    def __new__(cls,  #132 (line in Coconut source)
        compressLevel: CompressionLevel=defaultCompression,  #133 (line in Coconut source)
        compressMethod: Method=deflateMethod,  #134 (line in Coconut source)
        compressWindowBits: WindowBits=defaultWindowBits,  #135 (line in Coconut source)
        compressMemoryLevel: MemoryLevel=defaultMemoryLevel,  #136 (line in Coconut source)
        compressStrategy: CompressionStrategy=defaultStrategy,  #137 (line in Coconut source)
        compressBufferSize: int=16 * 1024,  #138 (line in Coconut source)
        compressDictionary: Maybe[bytes]=nothing):  #139 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (compressLevel, compressMethod, compressWindowBits, compressMemoryLevel, compressStrategy, compressBufferSize, compressDictionary))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #132 (line in Coconut source)
        _field_defaults = {"compressLevel": __new__.__defaults__[0], "compressMethod": __new__.__defaults__[1], "compressWindowBits": __new__.__defaults__[2], "compressMemoryLevel": __new__.__defaults__[3], "compressStrategy": __new__.__defaults__[4], "compressBufferSize": __new__.__defaults__[5], "compressDictionary": __new__.__defaults__[6]}  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compressLevel', 'compressMethod', 'compressWindowBits', 'compressMemoryLevel', 'compressStrategy', 'compressBufferSize', 'compressDictionary'))  #132 (line in Coconut source)

defaultCompressParams: CompressParams = CompressParams()  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


class DecompressParams(_coconut.NamedTuple("DecompressParams", [("decompressWindowBits", 'WindowBits'), ("decompressBufferSize", 'int'), ("decompressDictionary", 'Maybe[bytes]'), ("decompressAllMembers", 'bool')])):  #155 (line in Coconut source)
    """
    data DecompressParams = DecompressParams {
        decompressWindowBits :: WindowBits, decompressBufferSize :: Int,
        decompressDictionary :: Maybe ByteString, decompressAllMembers :: Bool
    }
    -- decompressAllMembers is for gzip files made by joining several together
    """  #167 (line in Coconut source)


    #: defaultDecompressParams :: DecompressParams
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('decompressWindowBits', 'decompressBufferSize', 'decompressDictionary', 'decompressAllMembers')  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        decompressWindowBits: WindowBits  #155 (line in Coconut source)
        decompressBufferSize: int  #155 (line in Coconut source)
        decompressDictionary: Maybe[bytes]  #155 (line in Coconut source)
        decompressAllMembers: bool  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decompressWindowBits, decompressBufferSize, decompressDictionary, decompressAllMembers,) = _coconut.data_field_getters(4)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    def __new__(cls,  #155 (line in Coconut source)
        decompressWindowBits: WindowBits=defaultWindowBits,  #156 (line in Coconut source)
        decompressBufferSize: int=32 * 1024,  #157 (line in Coconut source)
        decompressDictionary: Maybe[bytes]=nothing,  #158 (line in Coconut source)
        decompressAllMembers: bool=True):  #159 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decompressWindowBits, decompressBufferSize, decompressDictionary, decompressAllMembers))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #155 (line in Coconut source)
        _field_defaults = {"decompressWindowBits": __new__.__defaults__[0], "decompressBufferSize": __new__.__defaults__[1], "decompressDictionary": __new__.__defaults__[2], "decompressAllMembers": __new__.__defaults__[3]}  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decompressWindowBits', 'decompressBufferSize', 'decompressDictionary', 'decompressAllMembers'))  #155 (line in Coconut source)

defaultDecompressParams: DecompressParams = DecompressParams()  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)


# Errors:


class DecompressError(Exception):  #177 (line in Coconut source)
    """
    data DecompressError = TruncatedInput | DictionaryRequired | DictionaryMismatch | DataFormatError String
    """  #180 (line in Coconut source)
    _problem = ""  #181 (line in Coconut source)

    def __str__(self) -> str:  #183 (line in Coconut source)
        return f"Codec.Compression.Zlib: {self._problem}"  #183 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #183 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #183 (line in Coconut source)

class TruncatedInput(DecompressError):  #186 (line in Coconut source)
    """TruncatedInput :: DecompressError"""  #187 (line in Coconut source)
    _problem = "premature end of compressed data stream"  #188 (line in Coconut source)


class DictionaryRequired(DecompressError):  #191 (line in Coconut source)
    """DictionaryRequired :: DecompressError"""  #192 (line in Coconut source)
    _problem = "compressed data stream requires custom dictionary"  #193 (line in Coconut source)


class DictionaryMismatch(DecompressError):  #196 (line in Coconut source)
    """DictionaryMismatch :: DecompressError"""  #197 (line in Coconut source)
    _problem = "given dictionary does not match the expected one"  #198 (line in Coconut source)


class DataFormatError(DecompressError):  #201 (line in Coconut source)
    """DataFormatError :: String -> DecompressError"""  #202 (line in Coconut source)

    def __str__(self) -> str:  #204 (line in Coconut source)
        return (f"Codec.Compression.Zlib: compressed data stream format error ({self.args[0]})")  #205 (line in Coconut source)


    # Compressing and decompressing:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #204 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #204 (line in Coconut source)

if TYPE_CHECKING:  #212 (line in Coconut source)
    def _wbits(chosen: Format, bits: WindowBits) -> int:  #212 (line in Coconut source)
        """How zlib is told what the format is."""  #212 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #212 (line in Coconut source)
            if _coconut.isinstance(chosen, GZip):  #212 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #212 (line in Coconut source)
                    pass  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #212 (line in Coconut source)
            elif _coconut.isinstance(chosen, Zlib):  #212 (line in Coconut source)
                _coconut.match_unhandled(chosen)  #212 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #212 (line in Coconut source)
                    pass  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #212 (line in Coconut source)
            elif _coconut.isinstance(chosen, Raw):  #212 (line in Coconut source)
                _coconut.match_unhandled(chosen)  #212 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #212 (line in Coconut source)
                    pass  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #212 (line in Coconut source)
            elif _coconut.isinstance(chosen, GZipOrZlib):  #212 (line in Coconut source)
                _coconut.match_unhandled(chosen)  #212 (line in Coconut source)
                if _coconut.isinstance(bits, WindowBits):  #212 (line in Coconut source)
                    pass  #212 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut.match_must_be_total(bits)  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                _coconut.match_must_be_total(chosen)  #212 (line in Coconut source)
        if _coconut.isinstance(chosen, GZip) and _coconut.isinstance(bits, WindowBits):  #215 (line in Coconut source)
            _coconut_case_n_0 = bits.bits  #215 (line in Coconut source)
            return _coconut_case_n_0 + 16  #215 (line in Coconut source)
        if _coconut.isinstance(chosen, Zlib) and _coconut.isinstance(bits, WindowBits):  #216 (line in Coconut source)
            _coconut_case_n_1 = bits.bits  #216 (line in Coconut source)
            return _coconut_case_n_1  #216 (line in Coconut source)
        if _coconut.isinstance(chosen, Raw) and _coconut.isinstance(bits, WindowBits):  #217 (line in Coconut source)
            _coconut_case_n_2 = bits.bits  #217 (line in Coconut source)
            return -_coconut_case_n_2  #217 (line in Coconut source)
        if _coconut.isinstance(chosen, GZipOrZlib) and _coconut.isinstance(bits, WindowBits):  #218 (line in Coconut source)
            _coconut_case_n_3 = bits.bits  #218 (line in Coconut source)
            return _coconut_case_n_3 + 32  #218 (line in Coconut source)


        raise _coconut.NotImplementedError  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_match_params('2 chosen, bits', {"chosen": 'Format', "bits": 'WindowBits', "return": 'int'})  #212 (line in Coconut source)
    def _wbits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """How zlib is told what the format is."""  #212 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        if not _coconut_match_check_0:  #215 (line in Coconut source)
            if _coconut_match_args_len == 2:  #215 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #215 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, GZip)) and (_coconut.isinstance(_coconut_match_temp_1, WindowBits)):  #215 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is GZip and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, GZip, 'GZip', 0)  #215 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is WindowBits and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, WindowBits, 'WindowBits', 1)  #215 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #215 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_0 = True  #215 (line in Coconut source)
            if _coconut_match_check_0:  #215 (line in Coconut source)
                n = _coconut_match_set_name_n  #215 (line in Coconut source)

                return n + 16  #215 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            if _coconut_match_args_len == 2:  #216 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #216 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_4, Zlib)) and (_coconut.isinstance(_coconut_match_temp_5, WindowBits)):  #216 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Zlib and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, Zlib, 'Zlib', 0)  #216 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is WindowBits and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, WindowBits, 'WindowBits', 1)  #216 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #216 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[0]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                n = _coconut_match_set_name_n  #216 (line in Coconut source)

                return n  #216 (line in Coconut source)

        if not _coconut_match_check_0:  #217 (line in Coconut source)
            if _coconut_match_args_len == 2:  #217 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #217 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, Raw)) and (_coconut.isinstance(_coconut_match_temp_9, WindowBits)):  #217 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Raw and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, Raw, 'Raw', 0)  #217 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is WindowBits and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, WindowBits, 'WindowBits', 1)  #217 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #217 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_11[0]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                n = _coconut_match_set_name_n  #217 (line in Coconut source)

                return -n  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            if _coconut_match_args_len == 2:  #218 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #218 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, GZipOrZlib)) and (_coconut.isinstance(_coconut_match_temp_13, WindowBits)):  #218 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is GZipOrZlib and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, GZipOrZlib, 'GZipOrZlib', 0)  #218 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is WindowBits and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, WindowBits, 'WindowBits', 1)  #218 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #218 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_15[0]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                n = _coconut_match_set_name_n  #218 (line in Coconut source)

                return n + 32  #218 (line in Coconut source)



        if _coconut_match_check_0 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wbits', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




if TYPE_CHECKING:  #221 (line in Coconut source)
    def _strategy(strategy: CompressionStrategy) -> int:  #221 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #221 (line in Coconut source)
            if _coconut.isinstance(strategy, DefaultStrategy) or _coconut.isinstance(strategy, Filtered) or _coconut.isinstance(strategy, HuffmanOnly) or _coconut.isinstance(strategy, RLE) or _coconut.isinstance(strategy, Fixed):  #221 (line in Coconut source)
                pass  #221 (line in Coconut source)
            else:  #221 (line in Coconut source)
                _coconut.match_must_be_total(strategy)  #221 (line in Coconut source)
        if _coconut.isinstance(strategy, DefaultStrategy):  #223 (line in Coconut source)
            return _zlib.Z_DEFAULT_STRATEGY  #223 (line in Coconut source)
        if _coconut.isinstance(strategy, Filtered):  #224 (line in Coconut source)
            return _zlib.Z_FILTERED  #224 (line in Coconut source)
        if _coconut.isinstance(strategy, HuffmanOnly):  #225 (line in Coconut source)
            return _zlib.Z_HUFFMAN_ONLY  #225 (line in Coconut source)
        if _coconut.isinstance(strategy, RLE):  #226 (line in Coconut source)
            return 3  #226 (line in Coconut source)
        if _coconut.isinstance(strategy, Fixed):  #227 (line in Coconut source)
            return 4  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    @_coconut_match_params('1 strategy', {"strategy": 'CompressionStrategy', "return": 'int'})  #221 (line in Coconut source)
    def _strategy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_1:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, DefaultStrategy):  #223 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, DefaultStrategy, 'DefaultStrategy', 0)  #223 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)

                return _zlib.Z_DEFAULT_STRATEGY  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Filtered):  #224 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Filtered, 'Filtered', 0)  #224 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)

                return _zlib.Z_FILTERED  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, HuffmanOnly):  #225 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, HuffmanOnly, 'HuffmanOnly', 0)  #225 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_1 = True  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)

                return _zlib.Z_HUFFMAN_ONLY  #225 (line in Coconut source)

        if not _coconut_match_check_1:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, RLE):  #226 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, RLE, 'RLE', 0)  #226 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_1 = True  #226 (line in Coconut source)
            if _coconut_match_check_1:  #226 (line in Coconut source)

                return 3  #226 (line in Coconut source)

        if not _coconut_match_check_1:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Fixed):  #227 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, Fixed, 'Fixed', 0)  #227 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)

                return 4  #227 (line in Coconut source)



        if _coconut_match_check_1 is False:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strategy', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)




def compress(chosen: Format, params: CompressParams, contents: bytes) -> bytes:  #230 (line in Coconut source)
    """
    compress :: Format -> CompressParams -> ByteString -> ByteString
    """  #233 (line in Coconut source)
    # (gzip has no dictionaries)
    dictionary = (  #235 (line in Coconut source)
        maybe({}, lambda given: {"zdict": given}, params.compressDictionary)  #236 (line in Coconut source)
        if chosen not in (GZip(), GZipOrZlib())  #237 (line in Coconut source)
        else {})  #238 (line in Coconut source)
    compressor = _zlib.compressobj(  #240 (line in Coconut source)
        params.compressLevel.level,  #241 (line in Coconut source)
        _zlib.DEFLATED,  #242 (line in Coconut source)
        _wbits(chosen, params.compressWindowBits),  #243 (line in Coconut source)
        params.compressMemoryLevel.level,  #244 (line in Coconut source)
        _strategy(params.compressStrategy),  #245 (line in Coconut source)
        **dictionary)  #246 (line in Coconut source)
    return compressor.compress(contents) + compressor.flush()  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compress)  #230 (line in Coconut source)


def decompress(chosen: Format, params: DecompressParams, contents: bytes) -> bytes:  #251 (line in Coconut source)
    """
    decompress :: Format -> DecompressParams -> ByteString -> ByteString
    -- throws a DecompressError if it can't
    """  #255 (line in Coconut source)
    return b"".join(_members(chosen, params, contents))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompress)  #251 (line in Coconut source)


def _members(chosen: Format, params: DecompressParams, contents: bytes) -> _coconut.typing.Iterable[bytes]:  #259 (line in Coconut source)
    """What each of the files that were joined together has in it."""  #260 (line in Coconut source)
    decompressor = _zlib.decompressobj(_wbits(chosen, params.decompressWindowBits), **maybe({},  #261 (line in Coconut source)
        lambda given: {"zdict": given},  #263 (line in Coconut source)
        params.decompressDictionary if chosen in (Zlib(), Raw()) else nothing))  #264 (line in Coconut source)
    attempt = safe_call(decompressor.decompress, contents)  #266 (line in Coconut source)
    result, left = attempt.result, decompressor.unused_data  #267 (line in Coconut source)
    if result is None:  #268 (line in Coconut source)
        raise _explained(str(attempt.error)) from attempt.error  #269 (line in Coconut source)
    elif not decompressor.eof:  #270 (line in Coconut source)
        raise TruncatedInput()  #271 (line in Coconut source)
    # (after a gzip file, whatever isn't another one is ignored)
    has_more = (  #273 (line in Coconut source)
        params.decompressAllMembers  #274 (line in Coconut source)
        and chosen in (GZip(), GZipOrZlib())  #275 (line in Coconut source)
        and left.startswith(b"\x1f\x8b"))  #276 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: _coconut_reiterable(_coconut_func() for _coconut_func in (lambda: result,)), lambda: (_members(chosen, params, left) if has_more else ()))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_members)  #259 (line in Coconut source)


def _explained(problem: str) -> DecompressError:  #281 (line in Coconut source)
    """zlib's error as one of ours, such as "Error -3 while decompressing data: incorrect header check"."""  #282 (line in Coconut source)
    return DictionaryRequired() if problem.startswith("Error 2 ") else (  #283 (line in Coconut source)
        DictionaryMismatch()  #284 (line in Coconut source)
        if "zdict" in problem  #285 (line in Coconut source)
        else DataFormatError(problem.split(": ")[-1]))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explained)  #281 (line in Coconut source)


__all__ = [  #290 (line in Coconut source)
    "Format",  #291 (line in Coconut source)
    "gzipFormat",  #292 (line in Coconut source)
    "zlibFormat",  #293 (line in Coconut source)
    "rawFormat",  #294 (line in Coconut source)
    "gzipOrZlibFormat",  #295 (line in Coconut source)
    "CompressionLevel",  #296 (line in Coconut source)
    "defaultCompression",  #297 (line in Coconut source)
    "noCompression",  #298 (line in Coconut source)
    "bestSpeed",  #299 (line in Coconut source)
    "bestCompression",  #300 (line in Coconut source)
    "compressionLevel",  #301 (line in Coconut source)
    "Method",  #302 (line in Coconut source)
    "deflateMethod",  #303 (line in Coconut source)
    "WindowBits",  #304 (line in Coconut source)
    "defaultWindowBits",  #305 (line in Coconut source)
    "windowBits",  #306 (line in Coconut source)
    "MemoryLevel",  #307 (line in Coconut source)
    "defaultMemoryLevel",  #308 (line in Coconut source)
    "minMemoryLevel",  #309 (line in Coconut source)
    "maxMemoryLevel",  #310 (line in Coconut source)
    "memoryLevel",  #311 (line in Coconut source)
    "CompressionStrategy",  #312 (line in Coconut source)
    "defaultStrategy",  #313 (line in Coconut source)
    "filteredStrategy",  #314 (line in Coconut source)
    "huffmanOnlyStrategy",  #315 (line in Coconut source)
    "rleStrategy",  #316 (line in Coconut source)
    "fixedStrategy",  #317 (line in Coconut source)
    "CompressParams",  #318 (line in Coconut source)
    "defaultCompressParams",  #319 (line in Coconut source)
    "DecompressParams",  #320 (line in Coconut source)
    "defaultDecompressParams",  #321 (line in Coconut source)
    "DecompressError",  #322 (line in Coconut source)
    "TruncatedInput",  #323 (line in Coconut source)
    "DictionaryRequired",  #324 (line in Coconut source)
    "DictionaryMismatch",  #325 (line in Coconut source)
    "DataFormatError",  #326 (line in Coconut source)
    "compress",  #327 (line in Coconut source)
    "decompress",  #328 (line in Coconut source)
    "GZip",  #329 (line in Coconut source)
    "Zlib",  #330 (line in Coconut source)
    "Raw",  #331 (line in Coconut source)
    "GZipOrZlib",  #332 (line in Coconut source)
    "DefaultStrategy",  #333 (line in Coconut source)
    "Filtered",  #334 (line in Coconut source)
    "HuffmanOnly",  #335 (line in Coconut source)
    "RLE",  #336 (line in Coconut source)
    "Fixed"]  #337 (line in Coconut source)
