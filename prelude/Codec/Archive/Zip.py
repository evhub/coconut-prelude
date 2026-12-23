#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc3bbc2

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Codec/Archive/Zip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Zip (the zip-archive package): making and reading zip archives
as values.

    archive = await addFilesToArchive([OptRecursive()], emptyArchive, ["src", "README.md"])
    await writeFile("src.zip", fromArchive(archive))      # from Data.ByteString

    archive = toArchive(await readFile("src.zip"))
    filesInArchive(archive)
    await extractFilesFromArchive([OptDestination("somewhere")], archive)

An archive can also be made and used without any files, from entries:

    fromArchive(addEntryToArchive(toEntry("hello.txt", 0, b"hello"), emptyArchive))
    fromEntry(findEntryByPath("hello.txt", archive).x) == b"hello"

Extracting never writes outside of the destination, but with
OptPreserveSymbolicLinks what the links are to isn't checked. Archives of
more than 4GB, which need the ZIP64 format, aren't supported.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



import calendar as _calendar  #22 (line in Coconut source)
import os as _os  #23 (line in Coconut source)
import secrets as _secrets  #24 (line in Coconut source)
import stat as _stat  #25 (line in Coconut source)
import struct as _struct  #26 (line in Coconut source)
import sys as _sys  #27 (line in Coconut source)
import time as _time  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)
import zlib as _zlib  #30 (line in Coconut source)

from prelude.base.io import IO  #32 (line in Coconut source)
from prelude.base.io import Unit  #32 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import either  #33 (line in Coconut source)
from prelude.base.types import error  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Raw import compress  #34 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Raw import decompress  #34 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #35 (line in Coconut source)
from prelude.Data.Binary.Get import getRemainingLazyByteString  #35 (line in Coconut source)
from prelude.Data.Binary.Put import Put  #36 (line in Coconut source)
from prelude.Data.Binary.Put import putByteString  #36 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #37 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #37 (line in Coconut source)


# Types:


class _coconut_union_CompressionMethod(_coconut.union_base):  #43 (line in Coconut source)
    """
    data CompressionMethod = Deflate | NoCompression
    """  #46 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Deflate], _coconut.typing.Type[NoCompression]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompressionMethod]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('Deflate', 'NoCompression')  #43 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CompressionMethod'))(_coconut_union_CompressionMethod)  #43 (line in Coconut source)
class Deflate(_coconut_union_CompressionMethod, _coconut.collections.namedtuple("Deflate", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class NoCompression(_coconut_union_CompressionMethod, _coconut.collections.namedtuple("NoCompression", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)



if TYPE_CHECKING:  #43 (line in Coconut source)
    CompressionMethod = Deflate | NoCompression  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union_CompressionMethod.__union_variants__ = (Deflate, NoCompression)  #43 (line in Coconut source)
    _coconut_union_CompressionMethod.__union__ = _coconut_union_CompressionMethod  #43 (line in Coconut source)
    CompressionMethod = _coconut_union_CompressionMethod  #43 (line in Coconut source)

class _coconut_union_EncryptionMethod(_coconut.union_base):  #51 (line in Coconut source)
    """
    data EncryptionMethod = NoEncryption | PKWAREEncryption Word8
    -- the byte is what a right password decrypts one of the first bytes to
    """  #55 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoEncryption], _coconut.typing.Type[PKWAREEncryption]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EncryptionMethod]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('NoEncryption', 'PKWAREEncryption')  #51 (line in Coconut source)
_coconut.class_named(_coconut_py_str('EncryptionMethod'))(_coconut_union_EncryptionMethod)  #51 (line in Coconut source)
class NoEncryption(_coconut_union_EncryptionMethod, _coconut.collections.namedtuple("NoEncryption", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class PKWAREEncryption(_coconut_union_EncryptionMethod, _coconut.typing.NamedTuple("PKWAREEncryption", [("check", 'int')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('check',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        check: int  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (check,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('check',))  #57 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    EncryptionMethod = NoEncryption | PKWAREEncryption  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_EncryptionMethod.__union_variants__ = (NoEncryption, PKWAREEncryption)  #51 (line in Coconut source)
    _coconut_union_EncryptionMethod.__union__ = _coconut_union_EncryptionMethod  #51 (line in Coconut source)
    EncryptionMethod = _coconut_union_EncryptionMethod  #51 (line in Coconut source)

class Entry(_coconut.typing.NamedTuple("Entry", [("eRelativePath", 'str'), ("eCompressionMethod", 'CompressionMethod'), ("eEncryptionMethod", 'EncryptionMethod'), ("eLastModified", 'int'), ("eCRC32", 'int'), ("eCompressedSize", 'int'), ("eUncompressedSize", 'int'), ("eExtraField", 'bytes'), ("eFileComment", 'bytes'), ("eVersionMadeBy", 'int'), ("eInternalFileAttributes", 'int'), ("eExternalFileAttributes", 'int'), ("eCompressedData", 'bytes')])):  #60 (line in Coconut source)
    """
    data Entry
    -- a file (or if its path ends in a /, a directory) in an archive. Made with
    --  toEntry or readEntry, and _replace. eLastModified is in seconds since
    --  1970, but in local time, as it is in archives
    """  #80 (line in Coconut source)


    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('eRelativePath', 'eCompressionMethod', 'eEncryptionMethod', 'eLastModified', 'eCRC32', 'eCompressedSize', 'eUncompressedSize', 'eExtraField', 'eFileComment', 'eVersionMadeBy', 'eInternalFileAttributes', 'eExternalFileAttributes', 'eCompressedData')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        eRelativePath: str  #60 (line in Coconut source)
        eCompressionMethod: CompressionMethod  #60 (line in Coconut source)
        eEncryptionMethod: EncryptionMethod  #60 (line in Coconut source)
        eLastModified: int  #60 (line in Coconut source)
        eCRC32: int  #60 (line in Coconut source)
        eCompressedSize: int  #60 (line in Coconut source)
        eUncompressedSize: int  #60 (line in Coconut source)
        eExtraField: bytes  #60 (line in Coconut source)
        eFileComment: bytes  #60 (line in Coconut source)
        eVersionMadeBy: int  #60 (line in Coconut source)
        eInternalFileAttributes: int  #60 (line in Coconut source)
        eExternalFileAttributes: int  #60 (line in Coconut source)
        eCompressedData: bytes  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eRelativePath, eCompressionMethod, eEncryptionMethod, eLastModified, eCRC32, eCompressedSize, eUncompressedSize, eExtraField, eFileComment, eVersionMadeBy, eInternalFileAttributes, eExternalFileAttributes, eCompressedData,) = _coconut.data_field_getters(13)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eRelativePath', 'eCompressionMethod', 'eEncryptionMethod', 'eLastModified', 'eCRC32', 'eCompressedSize', 'eUncompressedSize', 'eExtraField', 'eFileComment', 'eVersionMadeBy', 'eInternalFileAttributes', 'eExternalFileAttributes', 'eCompressedData'))  #60 (line in Coconut source)

class Archive(_coconut.typing.NamedTuple("Archive", [("zEntries", 'T.List[Entry]'), ("zSignature", 'Maybe[bytes]'), ("zComment", 'bytes')])):  #83 (line in Coconut source)
    """
    data Archive = Archive {zEntries :: [Entry], zSignature :: Maybe ByteString, zComment :: ByteString}
    -- a Binary, which fromArchive and toArchive are encode and decode for
    """  #87 (line in Coconut source)

    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('zEntries', 'zSignature', 'zComment')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        zEntries: T.List[Entry]  #83 (line in Coconut source)
        zSignature: Maybe[bytes]  #83 (line in Coconut source)
        zComment: bytes  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (zEntries, zSignature, zComment,) = _coconut.data_field_getters(3)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    def __new__(cls, zEntries: T.List[Entry], zSignature: Maybe[bytes]=nothing, zComment: bytes=b""):  #83 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (zEntries, zSignature, zComment))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #83 (line in Coconut source)
        _field_defaults = {"zSignature": __new__.__defaults__[0], "zComment": __new__.__defaults__[1]}  #83 (line in Coconut source)

    @_coconut_tco  #89 (line in Coconut source)
    def __putBinary__(self) -> Put:  #89 (line in Coconut source)
        return _coconut_tail_call_of(putByteString)(fromArchive(self))  #89 (line in Coconut source)


    @staticmethod  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def __getBinary__(*_: T.Any) -> Get[T.Any]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(getRemainingLazyByteString.__bind__)(lambda bs: Get.__pure__(toArchive(bs)))  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zEntries', 'zSignature', 'zComment'))  #93 (line in Coconut source)

class _coconut_union_ZipOption(_coconut.union_base):  #96 (line in Coconut source)
    """
    data ZipOption
      = OptRecursive                -- also add what's in directories
      | OptVerbose                  -- say what's done, on stderr
      | OptDestination FilePath     -- the directory to extract in
      | OptLocation FilePath Bool   -- where in the archive to add files, and
                                    --  whether to have their directories too
      | OptPreserveSymbolicLinks    -- have links, instead of what they're to
    """  #105 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    if TYPE_CHECKING:  #96 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OptRecursive], _coconut.typing.Type[OptVerbose], _coconut.typing.Type[OptDestination], _coconut.typing.Type[OptLocation], _coconut.typing.Type[OptPreserveSymbolicLinks]], ...]]'  #96 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ZipOption]]'  #96 (line in Coconut source)
    else:  #96 (line in Coconut source)
        _coconut_union_variants = ('OptRecursive', 'OptVerbose', 'OptDestination', 'OptLocation', 'OptPreserveSymbolicLinks')  #96 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ZipOption'))(_coconut_union_ZipOption)  #96 (line in Coconut source)
class OptRecursive(_coconut_union_ZipOption, _coconut.collections.namedtuple("OptRecursive", ()), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ()  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

class OptVerbose(_coconut_union_ZipOption, _coconut.collections.namedtuple("OptVerbose", ()), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ()  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

class OptDestination(_coconut_union_ZipOption, _coconut.typing.NamedTuple("OptDestination", [("path", 'str')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('path',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        path: str  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #108 (line in Coconut source)
class OptLocation(_coconut_union_ZipOption, _coconut.typing.NamedTuple("OptLocation", [("path", 'str'), ("append", 'bool')]), _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('path', 'append')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        path: str  #109 (line in Coconut source)
        append: bool  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, append,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'append'))  #109 (line in Coconut source)
class OptPreserveSymbolicLinks(_coconut_union_ZipOption, _coconut.collections.namedtuple("OptPreserveSymbolicLinks", ()), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ()  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)



if TYPE_CHECKING:  #96 (line in Coconut source)
    ZipOption = OptRecursive | OptVerbose | OptDestination | OptLocation | OptPreserveSymbolicLinks  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    _coconut_union_ZipOption.__union_variants__ = (OptRecursive, OptVerbose, OptDestination, OptLocation, OptPreserveSymbolicLinks)  #96 (line in Coconut source)
    _coconut_union_ZipOption.__union__ = _coconut_union_ZipOption  #96 (line in Coconut source)
    ZipOption = _coconut_union_ZipOption  #96 (line in Coconut source)

class ZipException(Exception):  #113 (line in Coconut source)
    """
    data ZipException
      = CRC32Mismatch FilePath
      | UnsafePath FilePath
      | CannotWriteEncryptedEntry FilePath
      | Zip64NotSupported String
    """  #120 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #122 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(T.Any, other).args)  #123 (line in Coconut source)


    def __hash__(self) -> int:  #126 (line in Coconut source)
        return hash((type(self), self.args))  #126 (line in Coconut source)


    def __str__(self) -> str:  #128 (line in Coconut source)
        return f"{type(self).__name__} {self.args[0]!r}"  #128 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #128 (line in Coconut source)

class CRC32Mismatch(ZipException):  #131 (line in Coconut source)
    """CRC32Mismatch :: FilePath -> ZipException -- the file was damaged"""  #132 (line in Coconut source)


class UnsafePath(ZipException):  #135 (line in Coconut source)
    """UnsafePath :: FilePath -> ZipException -- it's outside of the destination"""  #136 (line in Coconut source)


class CannotWriteEncryptedEntry(ZipException):  #139 (line in Coconut source)
    """CannotWriteEncryptedEntry :: FilePath -> ZipException"""  #140 (line in Coconut source)


class Zip64NotSupported(ZipException):  #143 (line in Coconut source)
    """Zip64NotSupported :: String -> ZipException"""  #144 (line in Coconut source)


# Archives:

#: emptyArchive :: Archive
emptyArchive = Archive([])  #150 (line in Coconut source)


def _parts(path: str) -> T.List[str]:  #153 (line in Coconut source)
    return [part for part in path.replace(_os.sep, "/").split("/") if part and part != "."]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #153 (line in Coconut source)


def _normalized(path: str) -> str:  #157 (line in Coconut source)
    """A path as it's written in an archive, relative and with /s."""  #158 (line in Coconut source)
    return "/".join(_parts(path)) + "/" * (path.endswith(("/", _os.sep)) and bool(_parts(path)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normalized)  #157 (line in Coconut source)


def filesInArchive(archive: Archive) -> T.List[str]:  #162 (line in Coconut source)
    """
    filesInArchive :: Archive -> [FilePath]
    """  #165 (line in Coconut source)
    return [entry.eRelativePath for entry in archive.zEntries]  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filesInArchive)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def deleteEntryFromArchive(path: str, archive: Archive) -> Archive:  #169 (line in Coconut source)
    """
    deleteEntryFromArchive :: FilePath -> Archive -> Archive
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(archive._replace)(zEntries=[  #173 (line in Coconut source)
        entry for entry in archive.zEntries if _normalized(entry.eRelativePath) != _normalized(path)])  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteEntryFromArchive)  #169 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def addEntryToArchive(entry: Entry, archive: Archive) -> Archive:  #178 (line in Coconut source)
    """
    addEntryToArchive :: Entry -> Archive -> Archive
    -- instead of any other entry with the same path
    """  #182 (line in Coconut source)
    _coconut_where_others_0 = deleteEntryFromArchive(entry.eRelativePath, archive)  #184 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_others_0._replace)(zEntries=[entry, *_coconut_where_others_0.zEntries])  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEntryToArchive)  #178 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def findEntryByPath(path: str, archive: Archive) -> Maybe[Entry]:  #187 (line in Coconut source)
    """
    findEntryByPath :: FilePath -> Archive -> Maybe Entry
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([  #191 (line in Coconut source)
        entry for entry in archive.zEntries if _normalized(entry.eRelativePath) == _normalized(path)])  #192 (line in Coconut source)


# Entries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findEntryByPath)  #187 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _decompressed(method: CompressionMethod, contents: bytes) -> bytes:  #199 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #199 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(method: CompressionMethod, contents: bytes) -> None:  #199 (line in Coconut source)
        if _coconut.isinstance(method, Deflate) or _coconut.isinstance(method, NoCompression):  #199 (line in Coconut source)
            pass  #199 (line in Coconut source)
        else:  #199 (line in Coconut source)
            _coconut.match_must_be_total(method)  #199 (line in Coconut source)

else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('1 method, contents', {"method": 'CompressionMethod', "contents": 'bytes', "return": 'bytes'})  #200 (line in Coconut source)
    def _decompressed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #199 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_0:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #201 (line in Coconut source)
                contents = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("contents" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contents")  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Deflate):  #201 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Deflate and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Deflate, 'Deflate', 0)  #201 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_temp_1  #201 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_0 = True  #201 (line in Coconut source)
            if _coconut_match_check_0:  #201 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #201 (line in Coconut source)

                return _coconut_tail_call_of(decompress)(contents)  #201 (line in Coconut source)

        if not _coconut_match_check_0:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #202 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #202 (line in Coconut source)
                contents = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("contents" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #202 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contents")  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, NoCompression):  #202 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is NoCompression and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, NoCompression, 'NoCompression', 0)  #202 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_temp_4  #202 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_0 = True  #202 (line in Coconut source)
            if _coconut_match_check_0:  #202 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #202 (line in Coconut source)

                return contents  #202 (line in Coconut source)



        if _coconut_match_check_0 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decompressed:', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




@_coconut_tco  #205 (line in Coconut source)
def fromEntry(entry: Entry) -> bytes:  #205 (line in Coconut source)
    """
    fromEntry :: Entry -> ByteString
    -- what's in an entry that isn't encrypted
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_decompressed)(entry.eCompressionMethod, entry.eCompressedData)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntry)  #205 (line in Coconut source)


def isEncryptedEntry(entry: Entry) -> bool:  #213 (line in Coconut source)
    """
    isEncryptedEntry :: Entry -> Bool
    """  #216 (line in Coconut source)
    return (isinstance)(entry.eEncryptionMethod, PKWAREEncryption)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEncryptedEntry)  #213 (line in Coconut source)


def toEntry(path: str, modtime: int, contents: bytes) -> Entry:  #220 (line in Coconut source)
    """
    toEntry :: FilePath -> Integer -> ByteString -> Entry
    -- an entry whose path, time, and contents are these. It's only compressed
    --  if that makes it smaller
    """  #225 (line in Coconut source)
    if len(contents) >= 0xFFFFFFFF:  #226 (line in Coconut source)
        raise Zip64NotSupported(f"{path}: entry of 4GB or more requires ZIP64")  #227 (line in Coconut source)
    compressed = compress(contents)  #228 (line in Coconut source)
    is_smaller = len(compressed) < len(contents)  #229 (line in Coconut source)
    data_ = compressed if is_smaller else contents  #230 (line in Coconut source)
    return Entry(  #231 (line in Coconut source)
        eRelativePath=_normalized(path),  #232 (line in Coconut source)
        eCompressionMethod=Deflate() if is_smaller else NoCompression(),  #233 (line in Coconut source)
        eEncryptionMethod=NoEncryption(),  #234 (line in Coconut source)
        eLastModified=modtime,  #235 (line in Coconut source)
        eCRC32=_zlib.crc32(contents),  #236 (line in Coconut source)
        eCompressedSize=len(data_),  #237 (line in Coconut source)
        eUncompressedSize=len(contents),  #238 (line in Coconut source)
        eExtraField=b"",  #239 (line in Coconut source)
        eFileComment=b"",  #240 (line in Coconut source)
        eVersionMadeBy=0,  #241 (line in Coconut source)
        eInternalFileAttributes=0,  #242 (line in Coconut source)
        eExternalFileAttributes=0,  #243 (line in Coconut source)
        eCompressedData=data_)  #244 (line in Coconut source)


# PKWARE's encryption:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntry)  #220 (line in Coconut source)


def _crc_step(x: int) -> int:  #251 (line in Coconut source)
    return x >> 1 ^ 0xEDB88320 if x & 1 else x >> 1  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crc_step)  #251 (line in Coconut source)


_CRC_TABLE = [_coconut_iter_getitem(iterate(_crc_step, n), 8) for n in range(256)]  #254 (line in Coconut source)

if TYPE_CHECKING:  #256 (line in Coconut source)
    _Keys = _coconut.TypeAliasType("_Keys", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    _Keys = _coconut_type_alias('_Keys', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #256 (line in Coconut source)



def _crc_byte(key: int, byte: int) -> int:  #259 (line in Coconut source)
    return key >> 8 ^ _CRC_TABLE[(key ^ byte) & 0xFF]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crc_byte)  #259 (line in Coconut source)


def _next_keys(keys: _Keys, byte: int) -> _Keys:  #262 (line in Coconut source)
    a, b, c = keys  #263 (line in Coconut source)
    new_a = _crc_byte(a, byte)  #264 (line in Coconut source)
    new_b = ((b + (new_a & 0xFF)) * 134775813 + 1) & 0xFFFFFFFF  #265 (line in Coconut source)
    return (new_a, new_b, _crc_byte(c, new_b >> 24))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_keys)  #262 (line in Coconut source)


def _decrypted_byte(before: (_coconut.typing.Tuple[_Keys, int]), byte: int) -> (_coconut.typing.Tuple[_Keys, int]):  #269 (line in Coconut source)
    keys, _ = before  #270 (line in Coconut source)
    x = keys[2] | 2  #271 (line in Coconut source)
    out = byte ^ x * (x ^ 1) >> 8 & 0xFF  #272 (line in Coconut source)
    return (_next_keys(keys, out), out)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decrypted_byte)  #269 (line in Coconut source)


def _decrypted(password: str, contents: bytes) -> bytes:  #276 (line in Coconut source)
    keys: _Keys = reduce(_next_keys, password.encode(), (0x12345678, 0x23456789, 0x34567890))  #277 (line in Coconut source)
    return bytes((out for _, out in _coconut_iter_getitem(scan(_decrypted_byte, contents, (keys, 0)), _coconut.slice(1, None))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decrypted)  #276 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def fromEncryptedEntry(password: str, entry: Entry) -> Maybe[bytes]:  #281 (line in Coconut source)
    """
    fromEncryptedEntry :: String -> Entry -> Maybe ByteString
    -- what's in an entry, or Nothing if that isn't its password. (One in 256
    --  wrong passwords isn't noticed, and gives something else)
    """  #286 (line in Coconut source)
    _coconut_case_match_to_0 = entry.eEncryptionMethod  #287 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #288 (line in Coconut source)
    if TYPE_CHECKING:  #288 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #288 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, NoEncryption):  #288 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NoEncryption and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, NoEncryption, 'NoEncryption', 0)  #288 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #288 (line in Coconut source)
            _coconut_case_match_check_0 = True  #288 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #288 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromEntry(entry))  #289 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #290 (line in Coconut source)
        if TYPE_CHECKING:  #290 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #290 (line in Coconut source)
            _coconut_match_set_name_check = _coconut_sentinel  #290 (line in Coconut source)
            check = _coconut_sentinel  #290 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PKWAREEncryption):  #290 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is PKWAREEncryption and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, PKWAREEncryption, 'PKWAREEncryption', 1)  #290 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #290 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_match_temp_7[0]  #290 (line in Coconut source)
                _coconut_case_match_check_0 = True  #290 (line in Coconut source)
        if _coconut_case_match_check_0:  #290 (line in Coconut source)
            check = _coconut_match_set_name_check  #290 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #290 (line in Coconut source)
            contents = _decrypted(password, entry.eCompressedData)  #291 (line in Coconut source)
            is_right = len(contents) >= 12 and contents[11] == check  #292 (line in Coconut source)
            if is_right:  #293 (line in Coconut source)
                return _coconut_tail_call_of(Just)(_decompressed(entry.eCompressionMethod, contents[12:]))  #293 (line in Coconut source)
            return nothing  #293 (line in Coconut source)


# Times, which archives have to the nearest two seconds, from 1980 to 2107:


    if _coconut_case_match_check_0 is False:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #287 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NoEncryption) or _coconut.isinstance(_coconut_case_match_to_0, PKWAREEncryption):  #287 (line in Coconut source)
                _coconut.match_already_handled()  #287 (line in Coconut source)
            else:  #287 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #287 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #287 (line in Coconut source)
            try: assert not _coconut.isinstance(entry.eEncryptionMethod, (NoEncryption, PKWAREEncryption))  #287 (line in Coconut source)
            finally: pass  #287 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEncryptedEntry)  #281 (line in Coconut source)


def _to_dos(epoch: int) -> (_coconut.typing.Tuple[int, int]):  #299 (line in Coconut source)
    """A time and a date, as they're written."""  #300 (line in Coconut source)
    t = _time.gmtime(max(315532800, min(epoch, 4354819198)))  #301 (line in Coconut source)
    return (  #302 (line in Coconut source)
        t.tm_sec // 2 | t.tm_min << 5 | t.tm_hour << 11,  #303 (line in Coconut source)
        t.tm_mday | t.tm_mon << 5 | t.tm_year - 1980 << 9)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_dos)  #299 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _from_dos(time: int, date: int) -> int:  #308 (line in Coconut source)
    year = 1980 + (date >> 9)  #309 (line in Coconut source)
    month = max(1, min(date >> 5 & 0xF, 12))  #310 (line in Coconut source)
    day = max(1, min(date & 0x1F, _calendar.monthrange(year, month)[1]))  #311 (line in Coconut source)
    return _coconut_tail_call_of(_calendar.timegm)((year, month, day, time >> 11, time >> 5 & 0x3F, 2 * (time & 0x1F)))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_dos)  #308 (line in Coconut source)


def _zone(epoch: float) -> int:  #315 (line in Coconut source)
    """How far local time is ahead of UTC, at some time."""  #316 (line in Coconut source)
    return _time.localtime(epoch).tm_gmtoff  #317 (line in Coconut source)


# Writing archives:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zone)  #315 (line in Coconut source)


_LOCAL = _struct.Struct("<4s5H3I2H")  #322 (line in Coconut source)
_CENTRAL = _struct.Struct("<4s6H3I5H2I")  #323 (line in Coconut source)
_END = _struct.Struct("<4s4H2IH")  #324 (line in Coconut source)

#: the flag for names that are in UTF-8
_UTF8 = 0x800  #327 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    def _method_code(method: CompressionMethod) -> int:  #330 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #330 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(method: CompressionMethod) -> None:  #330 (line in Coconut source)
        if _coconut.isinstance(method, NoCompression) or _coconut.isinstance(method, Deflate):  #330 (line in Coconut source)
            pass  #330 (line in Coconut source)
        else:  #330 (line in Coconut source)
            _coconut.match_must_be_total(method)  #330 (line in Coconut source)

else:  #330 (line in Coconut source)
    @_coconut_match_params('1 method', {"method": 'CompressionMethod', "return": 'int'})  #330 (line in Coconut source)
    def _method_code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #330 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #330 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
        if not _coconut_match_check_1:  #332 (line in Coconut source)
            if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, NoCompression):  #332 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is NoCompression and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, NoCompression, 'NoCompression', 0)  #332 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_1 = True  #332 (line in Coconut source)
            if _coconut_match_check_1:  #332 (line in Coconut source)

                return 0  #332 (line in Coconut source)

        if not _coconut_match_check_1:  #333 (line in Coconut source)
            if TYPE_CHECKING:  #333 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #333 (line in Coconut source)
            if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Deflate):  #333 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Deflate and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Deflate, 'Deflate', 0)  #333 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_1 = True  #333 (line in Coconut source)
            if _coconut_match_check_1:  #333 (line in Coconut source)

                return 8  #333 (line in Coconut source)



        if _coconut_match_check_1 is False:  #330 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _method_code:', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)




@_coconut_tco  #336 (line in Coconut source)
def _path_bytes(entry: Entry) -> bytes:  #336 (line in Coconut source)
    return _coconut_tail_call_of(_normalized(entry.eRelativePath).encode)("utf-8", "surrogateescape")  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_bytes)  #336 (line in Coconut source)


def _common(entry: Entry) -> T.List[int]:  #340 (line in Coconut source)
    """What an entry has in both of its headers."""  #341 (line in Coconut source)
    return [  #342 (line in Coconut source)
        20,  # (the version that's needed: 2.0)  #343 (line in Coconut source)
        _UTF8,  #344 (line in Coconut source)
        _method_code(entry.eCompressionMethod),  #345 (line in Coconut source)
        *_to_dos(entry.eLastModified),  #346 (line in Coconut source)
        entry.eCRC32,  #347 (line in Coconut source)
        entry.eCompressedSize,  #348 (line in Coconut source)
        entry.eUncompressedSize,  #349 (line in Coconut source)
        len(_path_bytes(entry)),  #350 (line in Coconut source)
        len(entry.eExtraField)]  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #340 (line in Coconut source)


def _local_file(entry: Entry) -> bytes:  #355 (line in Coconut source)
    return b"".join([  #356 (line in Coconut source)
        _LOCAL.pack(b"PK\3\4", *_common(entry)),  #357 (line in Coconut source)
        _path_bytes(entry),  #358 (line in Coconut source)
        entry.eExtraField,  #359 (line in Coconut source)
        entry.eCompressedData])  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_file)  #355 (line in Coconut source)


def _central_header(entry: Entry, offset: int) -> bytes:  #364 (line in Coconut source)
    return b"".join([  #365 (line in Coconut source)
        _CENTRAL.pack(  #366 (line in Coconut source)
            b"PK\1\2",  #367 (line in Coconut source)
            entry.eVersionMadeBy,  #368 (line in Coconut source)
            *_common(entry),  #369 (line in Coconut source)
            len(entry.eFileComment),  #370 (line in Coconut source)
            0,  # (the number of a disk)  #371 (line in Coconut source)
            entry.eInternalFileAttributes,  #372 (line in Coconut source)
            entry.eExternalFileAttributes,  #373 (line in Coconut source)
            offset),  #374 (line in Coconut source)
        _path_bytes(entry),  #376 (line in Coconut source)
        entry.eExtraField,  #377 (line in Coconut source)
        entry.eFileComment])  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_central_header)  #364 (line in Coconut source)


def fromArchive(archive: Archive) -> bytes:  #382 (line in Coconut source)
    """
    fromArchive :: Archive -> ByteString
    """  #385 (line in Coconut source)
    if len(archive.zEntries) >= 0xFFFF:  #386 (line in Coconut source)
        raise Zip64NotSupported("65535 or more entries require ZIP64")  #387 (line in Coconut source)
    files = list(map(_local_file, archive.zEntries))  #388 (line in Coconut source)
    *offsets, end = scan((_coconut.operator.add), map(len, files), 0)  #389 (line in Coconut source)
    if end >= 0xFFFFFFFF:  #390 (line in Coconut source)
        raise Zip64NotSupported("archive of 4GB or more requires ZIP64")  #391 (line in Coconut source)
    headers = b"".join(map(_central_header, archive.zEntries, offsets))  #392 (line in Coconut source)
    signature = b"".join(  #393 (line in Coconut source)
        (_struct.pack("<4sH", b"PK\5\5", len(signed)) + signed for signed in maybeToList(archive.zSignature)))  #394 (line in Coconut source)
    count_ = len(files)  #396 (line in Coconut source)
    last = _END.pack(b"PK\5\6", 0, 0, count_, count_, len(headers), end, len(archive.zComment))  #397 (line in Coconut source)
    return b"".join([*files, headers, signature, last, archive.zComment])  #398 (line in Coconut source)


# Reading archives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArchive)  #382 (line in Coconut source)


class _NotAnArchive(Exception):  #404 (line in Coconut source)
    """Something that's wrong with an archive."""  #405 (line in Coconut source)


def _checked(is_right: bool, message: str) -> None:  #408 (line in Coconut source)
    if not is_right:  #409 (line in Coconut source)
        raise _NotAnArchive(message)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #408 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def _find_end(contents: bytes, before: int) -> int:  #413 (line in Coconut source)
    """Where the last part is, which has a comment that goes on to the end."""  #414 (line in Coconut source)
    while True:  #413 (line in Coconut source)
        found = contents.rfind(b"PK\5\6", 0, before)  #415 (line in Coconut source)
        _checked(found >= 0, "Did not find end of central directory signature")  #416 (line in Coconut source)
        is_end = (  #417 (line in Coconut source)
            found + _END.size <= len(contents)  #418 (line in Coconut source)
            and found + _END.size + _END.unpack_from(contents, found)[-1] <= len(contents))  #419 (line in Coconut source)
        if is_end:  #421 (line in Coconut source)
            return found  #421 (line in Coconut source)
        try:  #421 (line in Coconut source)
            _coconut_tre_check_0 = _find_end is _coconut_recursive_func_0  #421 (line in Coconut source)
        except _coconut.NameError:  #421 (line in Coconut source)
            _coconut_tre_check_0 = False  #421 (line in Coconut source)
        if _coconut_tre_check_0:  #421 (line in Coconut source)
            (contents, before,) = (contents, found + 3,)  #421 (line in Coconut source)
            continue  #421 (line in Coconut source)
        else:  #421 (line in Coconut source)
            return _coconut_tail_call_of(_find_end)(contents, found + 3)  #421 (line in Coconut source)
        return None  #413 (line in Coconut source)


_coconut_recursive_func_0 = _find_end  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_end)  #413 (line in Coconut source)


if TYPE_CHECKING:  #424 (line in Coconut source)
    def _method(code: int) -> CompressionMethod:  #424 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #424 (line in Coconut source)
else:  #424 (line in Coconut source)
    @_coconut_match_params('0 code', {"code": 'int', "return": 'CompressionMethod'})  #424 (line in Coconut source)
    def _method(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #424 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #424 (line in Coconut source)

        if TYPE_CHECKING:  #424 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #424 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
        if not _coconut_match_check_2:  #426 (line in Coconut source)
            if _coconut_match_args_len == 1:  #426 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #426 (line in Coconut source)
                    if not _coconut_match_kwargs:  #426 (line in Coconut source)
                        _coconut_match_check_2 = True  #426 (line in Coconut source)
            if _coconut_match_check_2:  #426 (line in Coconut source)

                return NoCompression()  #426 (line in Coconut source)

        if not _coconut_match_check_2:  #427 (line in Coconut source)
            if TYPE_CHECKING:  #427 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                if _coconut_match_args[0] == 8:  #427 (line in Coconut source)
                    if not _coconut_match_kwargs:  #427 (line in Coconut source)
                        _coconut_match_check_2 = True  #427 (line in Coconut source)
            if _coconut_match_check_2:  #427 (line in Coconut source)

                return Deflate()  #427 (line in Coconut source)

        if not _coconut_match_check_2:  #428 (line in Coconut source)
            if TYPE_CHECKING:  #428 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #428 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #428 (line in Coconut source)
                code = _coconut_sentinel  #428 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #428 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_12  #428 (line in Coconut source)
                if not _coconut_match_kwargs:  #428 (line in Coconut source)
                    _coconut_match_check_2 = True  #428 (line in Coconut source)
            if _coconut_match_check_2:  #428 (line in Coconut source)
                code = _coconut_match_set_name_code  #428 (line in Coconut source)

                raise _NotAnArchive(f"Unknown compression method {code}")  #429 (line in Coconut source)



        if _coconut_match_check_2 is False:  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _method:', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)




def _encryption(flags: int, crc: int, time: int) -> EncryptionMethod:  #432 (line in Coconut source)
    if not flags & 1:  #433 (line in Coconut source)
        return NoEncryption()  #434 (line in Coconut source)
    _checked(not flags & 0x40, "Strong encryption is not supported")  #435 (line in Coconut source)
    return PKWAREEncryption(time >> 8 if flags & 8 else crc >> 24)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encryption)  #432 (line in Coconut source)


def _contents_at(contents: bytes, start: int, size: int) -> bytes:  #439 (line in Coconut source)
    """What a file has, whose own header is at start."""  #440 (line in Coconut source)
    _checked(  #441 (line in Coconut source)
        contents[start:start + 4] == b"PK\3\4" and start + _LOCAL.size <= len(contents),  #442 (line in Coconut source)
        f"Unable to find data at offset {start}")  #443 (line in Coconut source)
    *_, path_size, extra_size = _LOCAL.unpack_from(contents, start)  #445 (line in Coconut source)
    data_at = start + _LOCAL.size + path_size + extra_size  #446 (line in Coconut source)
    _checked(data_at + size <= len(contents), "not enough bytes")  #447 (line in Coconut source)
    return contents[data_at:data_at + size]  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents_at)  #439 (line in Coconut source)


def _entry_at(contents: bytes, shift: int, at: int) -> (_coconut.typing.Tuple[Entry, int]):  #451 (line in Coconut source)
    """The entry whose header is at a place, and where the next one is."""  #452 (line in Coconut source)
    _checked(at + _CENTRAL.size <= len(contents), "not enough bytes")  #453 (line in Coconut source)
    (  #454 (line in Coconut source)
        _, made_by, needed, flags, method, time, date, crc, size, full_size,  #455 (line in Coconut source)
        path_size, extra_size, comment_size, _, internal, external, offset,  #456 (line in Coconut source)
        ) = _CENTRAL.unpack_from(contents, at)  #457 (line in Coconut source)
    _checked(needed & 0xFF <= 20, "This archive requires zip >= 2.0 to extract.")  #458 (line in Coconut source)
    _checked(size != 0xFFFFFFFF, "Can't read ZIP64 archive.")  #459 (line in Coconut source)
    path_at = at + _CENTRAL.size  #460 (line in Coconut source)
    extra_at = path_at + path_size  #461 (line in Coconut source)
    comment_at = extra_at + extra_size  #462 (line in Coconut source)
    path = contents[path_at:extra_at]  #463 (line in Coconut source)
    entry = Entry(  #464 (line in Coconut source)
        eRelativePath=path.decode("utf-8", "replace") if flags & _UTF8 else path.decode("cp437"),  #465 (line in Coconut source)
        eCompressionMethod=_method(method),  #466 (line in Coconut source)
        eEncryptionMethod=_encryption(flags, crc, time),  #467 (line in Coconut source)
        eLastModified=_from_dos(time, date),  #468 (line in Coconut source)
        eCRC32=crc,  #469 (line in Coconut source)
        eCompressedSize=size,  #470 (line in Coconut source)
        eUncompressedSize=full_size,  #471 (line in Coconut source)
        eExtraField=contents[extra_at:comment_at],  #472 (line in Coconut source)
        eFileComment=contents[comment_at:comment_at + comment_size],  #473 (line in Coconut source)
        eVersionMadeBy=made_by,  #474 (line in Coconut source)
        eInternalFileAttributes=internal,  #475 (line in Coconut source)
        eExternalFileAttributes=external,  #476 (line in Coconut source)
        eCompressedData=_contents_at(contents, shift + offset, size))  #477 (line in Coconut source)
    return (entry, comment_at + comment_size)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry_at)  #451 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def _signature_at(contents: bytes, at: int) -> Maybe[bytes]:  #482 (line in Coconut source)
    if contents[at:at + 4] != b"PK\5\5":  #483 (line in Coconut source)
        return nothing  #484 (line in Coconut source)
    size = int.from_bytes(contents[at + 4:at + 6], "little")  #485 (line in Coconut source)
    return _coconut_tail_call_of(Just)(contents[at + 6:at + 6 + size])  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signature_at)  #482 (line in Coconut source)


def _archive_in(contents: bytes) -> Archive:  #489 (line in Coconut source)
    end = _find_end(contents, len(contents))  #490 (line in Coconut source)
    *_, count_, size, start, comment_size = _END.unpack_from(contents, end)  #491 (line in Coconut source)
# (a program that extracts the archive can be before it)
    shift = 0 if contents[start:start + 4] in (b"PK\1\2", b"PK\5\6") else end - size - start  #493 (line in Coconut source)

    def step(place: (_coconut.typing.Tuple[int, int])) -> T.Any:  #495 (line in Coconut source)
        left, at = place  #496 (line in Coconut source)
        if not left:  #497 (line in Coconut source)
            return None  #498 (line in Coconut source)
        _checked(contents[at:at + 4] == b"PK\1\2", "Did not find an entry's header")  #499 (line in Coconut source)
        entry, after = _entry_at(contents, shift, at)  #500 (line in Coconut source)
        return ((entry, after), (left - 1, after))  #501 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T})  #495 (line in Coconut source)


    found: T.List[(_coconut.typing.Tuple[Entry, int])] = list(unfold(step, (count_, shift + start)))  #503 (line in Coconut source)
    comment_at = end + _END.size  #504 (line in Coconut source)
    return Archive(  #505 (line in Coconut source)
        [entry for entry, _ in found],  #506 (line in Coconut source)
        _signature_at(contents, found[-1][1] if found else shift + start),  #507 (line in Coconut source)
        contents[comment_at:comment_at + comment_size])  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_archive_in)  #489 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def toArchiveOrFail(contents: bytes) -> Either[str, Archive]:  #512 (line in Coconut source)
    """
    toArchiveOrFail :: ByteString -> Either String Archive
    """  #515 (line in Coconut source)
    try:  #516 (line in Coconut source)
        return Right(_archive_in(contents))  #517 (line in Coconut source)
    except _NotAnArchive as problem:  #518 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(problem))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toArchiveOrFail)  #512 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def toArchive(contents: bytes) -> Archive:  #522 (line in Coconut source)
    """
    toArchive :: ByteString -> Archive
    -- raises an error if it isn't one
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, toArchiveOrFail(contents))  #527 (line in Coconut source)


# Links:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toArchive)  #522 (line in Coconut source)


def entryCMode(entry: Entry) -> int:  #533 (line in Coconut source)
    """
    entryCMode :: Entry -> CMode
    -- the entry's type and permissions, if it was made on Unix
    """  #537 (line in Coconut source)
    return entry.eExternalFileAttributes >> 16  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryCMode)  #533 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def isEntrySymbolicLink(entry: Entry) -> bool:  #541 (line in Coconut source)
    """
    isEntrySymbolicLink :: Entry -> Bool
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(_stat.S_ISLNK)(entryCMode(entry))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEntrySymbolicLink)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def symbolicLinkEntryTarget(entry: Entry) -> Maybe[str]:  #548 (line in Coconut source)
    """
    symbolicLinkEntryTarget :: Entry -> Maybe FilePath
    -- what an entry is a link to
    """  #552 (line in Coconut source)
    if isEntrySymbolicLink(entry):  #555 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromEntry(entry).decode("utf-8", "surrogateescape"))  #554 (line in Coconut source)
    return nothing  #556 (line in Coconut source)


# Reading files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbolicLinkEntryTarget)  #548 (line in Coconut source)


def _said(opts: _coconut.typing.Sequence[ZipOption], message: str) -> None:  #563 (line in Coconut source)
    if OptVerbose() in opts:  #564 (line in Coconut source)
        print(message, file=_sys.stderr)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_said)  #563 (line in Coconut source)


if TYPE_CHECKING:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    def _located(path: str, opts: _coconut.typing.Sequence[ZipOption]) -> str:  #568 (line in Coconut source)
        """Where a path goes in an archive."""  #568 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #568 (line in Coconut source)
else:  #568 (line in Coconut source)
    @_coconut_tco  #568 (line in Coconut source)
    @_coconut_match_params('2 path, opts', {"path": 'str', "opts": '_coconut.typing.Sequence[ZipOption]', "return": 'str'})  #569 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #568 (line in Coconut source)
        """Where a path goes in an archive."""  #568 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #568 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #568 (line in Coconut source)
        while True:  #568 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #568 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #568 (line in Coconut source)

            if TYPE_CHECKING:  #568 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #568 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #568 (line in Coconut source)
            if not _coconut_match_check_3:  #571 (line in Coconut source)
                if TYPE_CHECKING:  #571 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #571 (line in Coconut source)
                    _coconut_match_set_name_location = _coconut_sentinel  #571 (line in Coconut source)
                    path = _coconut_sentinel  #571 (line in Coconut source)
                    location = _coconut_sentinel  #571 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #571 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #571 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #571 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #571 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #571 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, OptLocation):  #571 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is OptLocation and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, OptLocation, 'OptLocation', 2)  #571 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[1] is True):  #571 (line in Coconut source)
                                _coconut_match_set_name_location = _coconut_match_temp_15[0]  #571 (line in Coconut source)
                                if not _coconut_match_kwargs:  #571 (line in Coconut source)
                                    _coconut_match_check_3 = True  #571 (line in Coconut source)
                if _coconut_match_check_3:  #571 (line in Coconut source)
                    path = _coconut_match_set_name_path  #571 (line in Coconut source)
                    location = _coconut_match_set_name_location  #571 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #571 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _located:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #571 (line in Coconut source)

                    return _coconut_tail_call_of(_os.path.join)(location, path)  #571 (line in Coconut source)

            if not _coconut_match_check_3:  #572 (line in Coconut source)
                if not TYPE_CHECKING:  #572 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #572 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #572 (line in Coconut source)
                    if TYPE_CHECKING:  #572 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #572 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_sentinel  #572 (line in Coconut source)
                        _coconut_match_set_name_location = _coconut_sentinel  #572 (line in Coconut source)
                        path = _coconut_sentinel  #572 (line in Coconut source)
                        location = _coconut_sentinel  #572 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #572 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_args[0]  #572 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[1]  #572 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) >= 1):  #572 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #572 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, OptLocation):  #572 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is OptLocation and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, OptLocation, 'OptLocation', 2)  #572 (line in Coconut source)
                                if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_18[1] is False):  #572 (line in Coconut source)
                                    _coconut_match_set_name_location = _coconut_match_temp_18[0]  #572 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #572 (line in Coconut source)
                                        _coconut_match_check_3 = True  #572 (line in Coconut source)
                    if _coconut_match_check_3:  #572 (line in Coconut source)
                        path = _coconut_match_set_name_path  #572 (line in Coconut source)
                        location = _coconut_match_set_name_location  #572 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #572 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _located:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #572 (line in Coconut source)

                        return _coconut_tail_call_of(_os.path.join)(location, _os.path.basename(path))  #572 (line in Coconut source)

            if not _coconut_match_check_3:  #573 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #573 (line in Coconut source)
                    if TYPE_CHECKING:  #573 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #573 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_sentinel  #573 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_sentinel  #573 (line in Coconut source)
                        path = _coconut_sentinel  #573 (line in Coconut source)
                        rest = _coconut_sentinel  #573 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #573 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_args[0]  #573 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[1]  #573 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) >= 1):  #573 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut.list(_coconut_match_temp_19)[1:]  #573 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_20  #573 (line in Coconut source)
                            if not _coconut_match_kwargs:  #573 (line in Coconut source)
                                _coconut_match_check_3 = True  #573 (line in Coconut source)
                    if _coconut_match_check_3:  #573 (line in Coconut source)
                        path = _coconut_match_set_name_path  #573 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #573 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #573 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _located:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #573 (line in Coconut source)

                        try:  #573 (line in Coconut source)
                            _coconut_tre_check_0 = _located is _coconut_recursive_func_1  #573 (line in Coconut source)
                        except _coconut.NameError:  #573 (line in Coconut source)
                            _coconut_tre_check_0 = False  #573 (line in Coconut source)
                        if _coconut_tre_check_0:  #573 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(path, rest)  #573 (line in Coconut source)
                            continue  #573 (line in Coconut source)
                        else:  #573 (line in Coconut source)
                            return _coconut_tail_call_of(_located)(path, rest)  #573 (line in Coconut source)


            if not _coconut_match_check_3:  #574 (line in Coconut source)
                if TYPE_CHECKING:  #574 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #574 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #574 (line in Coconut source)
                    path = _coconut_sentinel  #574 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #574 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #574 (line in Coconut source)
                    if not _coconut_match_kwargs:  #574 (line in Coconut source)
                        _coconut_match_check_3 = True  #574 (line in Coconut source)
                if _coconut_match_check_3:  #574 (line in Coconut source)
                    path = _coconut_match_set_name_path  #574 (line in Coconut source)

                    return path  #574 (line in Coconut source)



            if _coconut_match_check_3 is False:  #568 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _located:', _coconut_match_args, _coconut_match_kwargs)  #568 (line in Coconut source)
            return None  #568 (line in Coconut source)

    _coconut_recursive_func_1 = _located  #568 (line in Coconut source)



def _read_file(path: str) -> bytes:  #577 (line in Coconut source)
    with open(path, "rb") as file:  #578 (line in Coconut source)
        return file.read()  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #577 (line in Coconut source)


def _read_entry(opts: _coconut.typing.Sequence[ZipOption], path: str) -> Entry:  #582 (line in Coconut source)
    status = _os.lstat(path)  #583 (line in Coconut source)
    is_link = _stat.S_ISLNK(status.st_mode)  #584 (line in Coconut source)
    is_directory = not is_link and _os.path.isdir(path)  #585 (line in Coconut source)
    whole = path + "/" if is_directory and not path.endswith("/") else path  #586 (line in Coconut source)
    contents = (  #587 (line in Coconut source)
        _os.fsencode(_os.readlink(path)) if is_link else b"" if is_directory else _read_file(path))  #588 (line in Coconut source)
    modified = int(status.st_mtime // 1)  #590 (line in Coconut source)
    entry = toEntry(_located(whole, opts), modified + _zone(modified), contents)._replace(  #591 (line in Coconut source)
        eExternalFileAttributes=status.st_mode << 16,  #592 (line in Coconut source)
        eVersionMadeBy=0x0300)  #593 (line in Coconut source)
    _said(opts, f"  adding: {entry.eRelativePath} ({_ratio(entry)})")  #595 (line in Coconut source)
    return entry  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_entry)  #582 (line in Coconut source)


def _ratio(entry: Entry) -> str:  #599 (line in Coconut source)
    """How an entry is compressed, and what that saves."""  #600 (line in Coconut source)
    saved = 1 - entry.eCompressedSize / entry.eUncompressedSize if entry.eUncompressedSize else 0  #601 (line in Coconut source)
    _coconut_case_match_to_1 = entry.eCompressionMethod  #602 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #603 (line in Coconut source)
    if TYPE_CHECKING:  #603 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #603 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Deflate):  #603 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Deflate and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Deflate, 'Deflate', 0)  #603 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #603 (line in Coconut source)
            _coconut_case_match_check_1 = True  #603 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #603 (line in Coconut source)
        return f"deflated {saved:.0%}"  #603 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #604 (line in Coconut source)
        if TYPE_CHECKING:  #604 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #604 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, NoCompression):  #604 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is NoCompression and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, NoCompression, 'NoCompression', 0)  #604 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #604 (line in Coconut source)
                _coconut_case_match_check_1 = True  #604 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #604 (line in Coconut source)
            return f"stored {saved:.0%}"  #604 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #602 (line in Coconut source)
        if TYPE_CHECKING:  #602 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #602 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Deflate) or _coconut.isinstance(_coconut_case_match_to_1, NoCompression):  #602 (line in Coconut source)
                _coconut.match_already_handled()  #602 (line in Coconut source)
            else:  #602 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #602 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #602 (line in Coconut source)

    raise _coconut_MatchError('return match entry.eCompressionMethod:', _coconut_case_match_to_1)  #602 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #599 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def readEntry(opts: _coconut.typing.Sequence[ZipOption], path: str) -> IO[Entry]:  #607 (line in Coconut source)
    """
    readEntry :: [ZipOption] -> FilePath -> IO Entry
    -- an entry for a file, a directory (without what's in it), or a link
    """  #611 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_entry(opts, path))  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readEntry)  #607 (line in Coconut source)


def _with_contents(opts: _coconut.typing.Sequence[ZipOption], inside: _coconut.typing.Sequence[str], path: str) -> _coconut.typing.Iterable[str]:  #615 (line in Coconut source)
    """A path, and everything in it, with links followed unless they're kept."""  #616 (line in Coconut source)
    if not _os.path.isdir(path) or OptPreserveSymbolicLinks() in opts and _os.path.islink(path):  #617 (line in Coconut source)
        return [path,]  #618 (line in Coconut source)
    real = _os.path.realpath(path)  #619 (line in Coconut source)
    if real in inside:  #620 (line in Coconut source)
# (a link to a directory that it's in, which would never end)
        return []  #622 (line in Coconut source)
    inner = sorted(_os.listdir(path))  #623 (line in Coconut source)
    found = flatten(  #624 (line in Coconut source)
        (_with_contents(opts, [*inside, real], name if path == "." else _os.path.join(path, name)) for name in inner))  #625 (line in Coconut source)
    return found if path == "." else _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [path,], _coconut_eager_thunk(lambda: found))))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_contents)  #615 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def _add_files(opts: _coconut.typing.Sequence[ZipOption], archive: Archive, paths: _coconut.typing.Iterable[str]) -> Archive:  #630 (line in Coconut source)
    every = flatten(map(_coconut_partial(_with_contents, opts, []), paths)) if OptRecursive() in opts else paths  #631 (line in Coconut source)
    entries = [_read_entry(opts, path) for path in dict.fromkeys(every)]  #632 (line in Coconut source)
# (the first of any that end up with the same path)
    added = {entry.eRelativePath: entry for entry in reversed(entries)}  #634 (line in Coconut source)
    kept = [entry for entry in archive.zEntries if _normalized(entry.eRelativePath) not in added]  #635 (line in Coconut source)
    firsts = [entry for entry in entries if added[entry.eRelativePath] is entry]  #636 (line in Coconut source)
    return _coconut_tail_call_of(archive._replace)(zEntries=firsts + kept)  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_files)  #630 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def addFilesToArchive(opts: _coconut.typing.Sequence[ZipOption], archive: Archive, paths: _coconut.typing.Iterable[str]) -> IO[Archive]:  #640 (line in Coconut source)
    """
    addFilesToArchive :: [ZipOption] -> Archive -> [FilePath] -> IO Archive
    -- with OptRecursive, all that's in directories too. They replace entries
    --  that have the same paths
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _add_files(opts, archive, paths))  #646 (line in Coconut source)


# Writing files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addFilesToArchive)  #640 (line in Coconut source)


def _check_path(path: str) -> None:  #652 (line in Coconut source)
    """Raises UnsafePath unless a path stays in the directory that it's from."""  #653 (line in Coconut source)
    native = path.replace("/", _os.sep)  #654 (line in Coconut source)
    parts = _parts(path)  #655 (line in Coconut source)
    depths = scan(lambda depth, part: depth + (-1 if part == ".." else 1), parts, 0)  #656 (line in Coconut source)
    if path.startswith("/") or _os.path.isabs(native) or _os.path.splitdrive(native)[0] or min(depths) < 0:  #657 (line in Coconut source)
        raise UnsafePath(path)  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_path)  #652 (line in Coconut source)


if TYPE_CHECKING:  #661 (line in Coconut source)
    @_coconut_tco  #661 (line in Coconut source)
    def _destination(opts: _coconut.typing.Sequence[ZipOption]) -> str:  #661 (line in Coconut source)
        """The directory that entries go in."""  #661 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #661 (line in Coconut source)
else:  #661 (line in Coconut source)
    @_coconut_tco  #661 (line in Coconut source)
    @_coconut_match_params('1 opts', {"opts": '_coconut.typing.Sequence[ZipOption]', "return": 'str'})  #662 (line in Coconut source)
    def _destination(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #661 (line in Coconut source)
        """The directory that entries go in."""  #661 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #661 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #661 (line in Coconut source)
        while True:  #661 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #661 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #661 (line in Coconut source)

            if TYPE_CHECKING:  #661 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #661 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #661 (line in Coconut source)
            if not _coconut_match_check_4:  #664 (line in Coconut source)
                if TYPE_CHECKING:  #664 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #664 (line in Coconut source)
                    path = _coconut_sentinel  #664 (line in Coconut source)
                if _coconut_match_args_len == 1:  #664 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #664 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) >= 1):  #664 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[0]  #664 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_24, OptDestination):  #664 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is OptDestination and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, OptDestination, 'OptDestination', 1)  #664 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #664 (line in Coconut source)
                                _coconut_match_set_name_path = _coconut_match_temp_25[0]  #664 (line in Coconut source)
                                if not _coconut_match_kwargs:  #664 (line in Coconut source)
                                    _coconut_match_check_4 = True  #664 (line in Coconut source)
                if _coconut_match_check_4:  #664 (line in Coconut source)
                    path = _coconut_match_set_name_path  #664 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #664 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _destination:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #664 (line in Coconut source)

                    return path  #664 (line in Coconut source)

            if not _coconut_match_check_4:  #665 (line in Coconut source)
                if TYPE_CHECKING:  #665 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #665 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #665 (line in Coconut source)
                    rest = _coconut_sentinel  #665 (line in Coconut source)
                if _coconut_match_args_len == 1:  #665 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #665 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) >= 1):  #665 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.list(_coconut_match_temp_26)[1:]  #665 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_27  #665 (line in Coconut source)
                        if not _coconut_match_kwargs:  #665 (line in Coconut source)
                            _coconut_match_check_4 = True  #665 (line in Coconut source)
                if _coconut_match_check_4:  #665 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #665 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #665 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _destination:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #665 (line in Coconut source)

                    try:  #665 (line in Coconut source)
                        _coconut_tre_check_0 = _destination is _coconut_recursive_func_2  #665 (line in Coconut source)
                    except _coconut.NameError:  #665 (line in Coconut source)
                        _coconut_tre_check_0 = False  #665 (line in Coconut source)
                    if _coconut_tre_check_0:  #665 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(rest)  #665 (line in Coconut source)
                        continue  #665 (line in Coconut source)
                    else:  #665 (line in Coconut source)
                        return _coconut_tail_call_of(_destination)(rest)  #665 (line in Coconut source)


            if not _coconut_match_check_4:  #666 (line in Coconut source)
                if TYPE_CHECKING:  #666 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #666 (line in Coconut source)
                if _coconut_match_args_len == 1:  #666 (line in Coconut source)
                    if not _coconut_match_kwargs:  #666 (line in Coconut source)
                        _coconut_match_check_4 = True  #666 (line in Coconut source)
                if _coconut_match_check_4:  #666 (line in Coconut source)

                    return ""  #666 (line in Coconut source)



            if _coconut_match_check_4 is False:  #661 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _destination:', _coconut_match_args, _coconut_match_kwargs)  #661 (line in Coconut source)
            return None  #661 (line in Coconut source)

    _coconut_recursive_func_2 = _destination  #661 (line in Coconut source)



def _replace_file(path: str, contents: bytes) -> None:  #669 (line in Coconut source)
    """Writes a whole file, or if something goes wrong, leaves the old one."""  #670 (line in Coconut source)
    temporary = f"{path}.{_secrets.token_hex(4)}.tmp"  #671 (line in Coconut source)
    try:  #672 (line in Coconut source)
        with open(temporary, "xb") as file:  #673 (line in Coconut source)
            file.write(contents)  #674 (line in Coconut source)
        _os.replace(temporary, path)  #675 (line in Coconut source)
    except BaseException:  #676 (line in Coconut source)
        if _os.path.exists(temporary):  #677 (line in Coconut source)
            _os.remove(temporary)  #678 (line in Coconut source)
        raise  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_file)  #669 (line in Coconut source)


def _write_contents(opts: _coconut.typing.Sequence[ZipOption], entry: Entry, path: str) -> None:  #682 (line in Coconut source)
    kind = "extracting" if entry.eCompressionMethod == NoCompression() else " inflating"  #683 (line in Coconut source)
    _said(opts, f"{kind}: {path}")  #684 (line in Coconut source)
    contents = fromEntry(entry)  #685 (line in Coconut source)
    if _zlib.crc32(contents) != entry.eCRC32:  #686 (line in Coconut source)
        raise CRC32Mismatch(path)  #687 (line in Coconut source)
    _replace_file(path, contents)  #688 (line in Coconut source)
    mode = entryCMode(entry) & 0o777  #689 (line in Coconut source)
    if entry.eVersionMadeBy >> 8 == 3 and mode:  #690 (line in Coconut source)
        _os.chmod(path, mode)  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_contents)  #682 (line in Coconut source)


def _write_entry(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> Unit:  #694 (line in Coconut source)
    if isEncryptedEntry(entry):  #695 (line in Coconut source)
        raise CannotWriteEncryptedEntry(entry.eRelativePath)  #696 (line in Coconut source)
    _check_path(entry.eRelativePath)  #697 (line in Coconut source)
    path = _os.path.join(_destination(opts), entry.eRelativePath)  #698 (line in Coconut source)
    directory = _os.path.dirname(path)  #699 (line in Coconut source)
    if directory and not _os.path.isdir(directory):  #700 (line in Coconut source)
        _said(opts, f"  creating: {directory}")  #701 (line in Coconut source)
        _os.makedirs(directory, exist_ok=True)  #702 (line in Coconut source)
    if not path.endswith("/"):  #703 (line in Coconut source)
        _write_contents(opts, entry, path)  #704 (line in Coconut source)
    time = entry.eLastModified - _zone(entry.eLastModified)  #705 (line in Coconut source)
    _os.utime(path, (time, time))  #706 (line in Coconut source)
    return ()  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_entry)  #694 (line in Coconut source)


@_coconut_tco  #710 (line in Coconut source)
def writeEntry(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> IO[Unit]:  #710 (line in Coconut source)
    """
    writeEntry :: [ZipOption] -> Entry -> IO ()
    -- writes the entry's file, in the destination if there is one, with its
    --  time and permissions
    """  #715 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_entry(opts, entry))  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeEntry)  #710 (line in Coconut source)


def _check_above(top: str, path: str) -> None:  #719 (line in Coconut source)
    """Raises UnsafePath if any directory that path is in is a link."""  #720 (line in Coconut source)
    above = _coconut_iter_getitem(scan(_os.path.join, _parts(path)[:-1], top), _coconut.slice(1, None))  #721 (line in Coconut source)
    if any(map(_os.path.islink, above)):  #722 (line in Coconut source)
        raise UnsafePath(path)  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_above)  #719 (line in Coconut source)


def _make_link(target: str, path: str) -> None:  #726 (line in Coconut source)
    try:  #727 (line in Coconut source)
        _os.symlink(target, path)  #728 (line in Coconut source)
    except FileExistsError:  #729 (line in Coconut source)
        _os.remove(path)  #730 (line in Coconut source)
        _os.symlink(target, path)  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_link)  #726 (line in Coconut source)


@_coconut_tco  #734 (line in Coconut source)
def _write_link(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> Unit:  #734 (line in Coconut source)
    if OptPreserveSymbolicLinks() not in opts or not isEntrySymbolicLink(entry):  #735 (line in Coconut source)
        return _coconut_tail_call_of(_write_entry)(opts, entry)  #736 (line in Coconut source)
    _check_path(entry.eRelativePath)  #737 (line in Coconut source)
    top = _destination(opts)  #738 (line in Coconut source)
    _check_above(top, entry.eRelativePath)  #739 (line in Coconut source)
    path = _os.path.join(top, entry.eRelativePath)  #740 (line in Coconut source)
    target = fromEntry(entry).decode("utf-8", "surrogateescape")  #741 (line in Coconut source)
    _said(opts, f"linking {path} to {target}")  #742 (line in Coconut source)
    _os.makedirs(_os.path.dirname(path) or ".", exist_ok=True)  #743 (line in Coconut source)
    _make_link(target, path)  #744 (line in Coconut source)
    return ()  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_link)  #734 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def writeSymbolicLinkEntry(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> IO[Unit]:  #748 (line in Coconut source)
    """
    writeSymbolicLinkEntry :: [ZipOption] -> Entry -> IO ()
    -- makes the link that an entry is, with OptPreserveSymbolicLinks. (What
    --  it's to isn't checked, so don't use it for archives from strangers)
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_link(opts, entry))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeSymbolicLinkEntry)  #748 (line in Coconut source)


def _extract(opts: _coconut.typing.Sequence[ZipOption], archive: Archive) -> Unit:  #757 (line in Coconut source)
    links, others = (lift((_coconut_comma_op))(_coconut_builtin_partial(  #758 (line in Coconut source)
        filter, isEntrySymbolicLink),  #759 (line in Coconut source)
        _coconut_builtin_partial(filter, _coconut_forward_compose(isEntrySymbolicLink, (_coconut.operator.not_)))))(  #760 (line in Coconut source)
        archive.zEntries)  #758 (line in Coconut source)
# (links are last, so that nothing is written through them)
    consume(map(_coconut_partial(_write_entry, opts), others))  #763 (line in Coconut source)
    consume(map(_coconut_partial(_write_link, opts), links))  #764 (line in Coconut source)
    return ()  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extract)  #757 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def extractFilesFromArchive(opts: _coconut.typing.Sequence[ZipOption], archive: Archive) -> IO[Unit]:  #768 (line in Coconut source)
    """
    extractFilesFromArchive :: [ZipOption] -> Archive -> IO ()
    """  #771 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _extract(opts, archive))  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractFilesFromArchive)  #768 (line in Coconut source)


__all__ = [  #775 (line in Coconut source)
    "CompressionMethod",  #776 (line in Coconut source)
    "EncryptionMethod",  #777 (line in Coconut source)
    "Entry",  #778 (line in Coconut source)
    "Archive",  #779 (line in Coconut source)
    "ZipOption",  #780 (line in Coconut source)
    "ZipException",  #781 (line in Coconut source)
    "CRC32Mismatch",  #782 (line in Coconut source)
    "UnsafePath",  #783 (line in Coconut source)
    "CannotWriteEncryptedEntry",  #784 (line in Coconut source)
    "Zip64NotSupported",  #785 (line in Coconut source)
    "emptyArchive",  #786 (line in Coconut source)
    "filesInArchive",  #787 (line in Coconut source)
    "deleteEntryFromArchive",  #788 (line in Coconut source)
    "addEntryToArchive",  #789 (line in Coconut source)
    "findEntryByPath",  #790 (line in Coconut source)
    "fromEntry",  #791 (line in Coconut source)
    "isEncryptedEntry",  #792 (line in Coconut source)
    "toEntry",  #793 (line in Coconut source)
    "fromEncryptedEntry",  #794 (line in Coconut source)
    "fromArchive",  #795 (line in Coconut source)
    "toArchiveOrFail",  #796 (line in Coconut source)
    "toArchive",  #797 (line in Coconut source)
    "entryCMode",  #798 (line in Coconut source)
    "isEntrySymbolicLink",  #799 (line in Coconut source)
    "symbolicLinkEntryTarget",  #800 (line in Coconut source)
    "readEntry",  #801 (line in Coconut source)
    "addFilesToArchive",  #802 (line in Coconut source)
    "writeEntry",  #803 (line in Coconut source)
    "writeSymbolicLinkEntry",  #804 (line in Coconut source)
    "extractFilesFromArchive",  #805 (line in Coconut source)
    "Deflate",  #806 (line in Coconut source)
    "NoCompression",  #807 (line in Coconut source)
    "NoEncryption",  #808 (line in Coconut source)
    "PKWAREEncryption",  #809 (line in Coconut source)
    "OptRecursive",  #810 (line in Coconut source)
    "OptVerbose",  #811 (line in Coconut source)
    "OptDestination",  #812 (line in Coconut source)
    "OptLocation",  #813 (line in Coconut source)
    "OptPreserveSymbolicLinks"]  #814 (line in Coconut source)
