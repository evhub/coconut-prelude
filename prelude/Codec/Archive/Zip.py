#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf1dababf

# Compiled with Coconut version 3.4.0-post_dev141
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
        raise _coconut.missing_package(_coconut_imp_err)  #29 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_CompressionMethod = _coconut.class_named(_coconut_py_str('CompressionMethod'))(_coconut_union_CompressionMethod)  #43 (line in Coconut source)
class Deflate(_coconut_union_CompressionMethod, _coconut.collections.namedtuple("Deflate", ()), _coconut.union_variant):  #47 (line in Coconut source)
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

class NoCompression(_coconut_union_CompressionMethod, _coconut.collections.namedtuple("NoCompression", ()), _coconut.union_variant):  #48 (line in Coconut source)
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



if TYPE_CHECKING:  #43 (line in Coconut source)
    CompressionMethod: _coconut.typing.TypeAlias = Deflate | NoCompression  #43 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_EncryptionMethod = _coconut.class_named(_coconut_py_str('EncryptionMethod'))(_coconut_union_EncryptionMethod)  #51 (line in Coconut source)
class NoEncryption(_coconut_union_EncryptionMethod, _coconut.collections.namedtuple("NoEncryption", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class PKWAREEncryption(_coconut_union_EncryptionMethod, _coconut.NamedTuple("PKWAREEncryption", [("check", 'int')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('check',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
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
    EncryptionMethod: _coconut.typing.TypeAlias = NoEncryption | PKWAREEncryption  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_EncryptionMethod.__union_variants__ = (NoEncryption, PKWAREEncryption)  #51 (line in Coconut source)
    _coconut_union_EncryptionMethod.__union__ = _coconut_union_EncryptionMethod  #51 (line in Coconut source)
    EncryptionMethod = _coconut_union_EncryptionMethod  #51 (line in Coconut source)

class Entry(_coconut.NamedTuple("Entry", [("eRelativePath", 'str'), ("eCompressionMethod", 'CompressionMethod'), ("eEncryptionMethod", 'EncryptionMethod'), ("eLastModified", 'int'), ("eCRC32", 'int'), ("eCompressedSize", 'int'), ("eUncompressedSize", 'int'), ("eExtraField", 'bytes'), ("eFileComment", 'bytes'), ("eVersionMadeBy", 'int'), ("eInternalFileAttributes", 'int'), ("eExternalFileAttributes", 'int'), ("eCompressedData", 'bytes')])):  #60 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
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

class Archive(_coconut.NamedTuple("Archive", [("zEntries", 'T.List[Entry]'), ("zSignature", 'Maybe[bytes]'), ("zComment", 'bytes')])):  #83 (line in Coconut source)
    """
    data Archive = Archive {zEntries :: [Entry], zSignature :: Maybe ByteString, zComment :: ByteString}
    -- a Binary, which fromArchive and toArchive are encode and decode for
    """  #91 (line in Coconut source)

    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('zEntries', 'zSignature', 'zComment')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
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
    def __new__(cls,  #83 (line in Coconut source)
        zEntries: T.List[Entry],  #84 (line in Coconut source)
        zSignature: Maybe[bytes]=nothing,  #85 (line in Coconut source)
        zComment: bytes=b""):  #86 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (zEntries, zSignature, zComment))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #83 (line in Coconut source)
        _field_defaults = {"zSignature": __new__.__defaults__[0], "zComment": __new__.__defaults__[1]}  #83 (line in Coconut source)

    @_coconut_tco  #93 (line in Coconut source)
    def __putBinary__(self) -> Put:  #93 (line in Coconut source)
        return _coconut_tail_call_of(putByteString)(fromArchive(self))  #93 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def __getBinary__(*_: T.Any) -> Get[T.Any]:  #96 (line in Coconut source)
        return _coconut_tail_call_of(getRemainingLazyByteString.__bind__)(lambda bs: Get.__pure__(toArchive(bs)))  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('zEntries', 'zSignature', 'zComment'))  #97 (line in Coconut source)

class _coconut_union_ZipOption(_coconut.union_base):  #100 (line in Coconut source)
    """
    data ZipOption
      = OptRecursive                -- also add what's in directories
      | OptVerbose                  -- say what's done, on stderr
      | OptDestination FilePath     -- the directory to extract in
      | OptLocation FilePath Bool   -- where in the archive to add files, and
                                    --  whether to have their directories too
      | OptPreserveSymbolicLinks    -- have links, instead of what they're to
    """  #109 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OptRecursive], _coconut.typing.Type[OptVerbose], _coconut.typing.Type[OptDestination], _coconut.typing.Type[OptLocation], _coconut.typing.Type[OptPreserveSymbolicLinks]], ...]]'  #100 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ZipOption]]'  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        _coconut_union_variants = ('OptRecursive', 'OptVerbose', 'OptDestination', 'OptLocation', 'OptPreserveSymbolicLinks')  #100 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ZipOption = _coconut.class_named(_coconut_py_str('ZipOption'))(_coconut_union_ZipOption)  #100 (line in Coconut source)
class OptRecursive(_coconut_union_ZipOption, _coconut.collections.namedtuple("OptRecursive", ()), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ()  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)

class OptVerbose(_coconut_union_ZipOption, _coconut.collections.namedtuple("OptVerbose", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class OptDestination(_coconut_union_ZipOption, _coconut.NamedTuple("OptDestination", [("path", 'str')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('path',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        path: str  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #112 (line in Coconut source)
class OptLocation(_coconut_union_ZipOption, _coconut.NamedTuple("OptLocation", [("path", 'str'), ("append", 'bool')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('path', 'append')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        path: str  #113 (line in Coconut source)
        append: bool  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, append,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'append'))  #113 (line in Coconut source)
class OptPreserveSymbolicLinks(_coconut_union_ZipOption, _coconut.collections.namedtuple("OptPreserveSymbolicLinks", ()), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ()  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)



if TYPE_CHECKING:  #100 (line in Coconut source)
    ZipOption: _coconut.typing.TypeAlias = OptRecursive | OptVerbose | OptDestination | OptLocation | OptPreserveSymbolicLinks  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _coconut_union_ZipOption.__union_variants__ = (OptRecursive, OptVerbose, OptDestination, OptLocation, OptPreserveSymbolicLinks)  #100 (line in Coconut source)
    _coconut_union_ZipOption.__union__ = _coconut_union_ZipOption  #100 (line in Coconut source)
    ZipOption = _coconut_union_ZipOption  #100 (line in Coconut source)

class ZipException(Exception):  #117 (line in Coconut source)
    """
    data ZipException
      = CRC32Mismatch FilePath
      | UnsafePath FilePath
      | CannotWriteEncryptedEntry FilePath
      | Zip64NotSupported String
    """  #124 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #126 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(T.Any, other).args)  #127 (line in Coconut source)


    def __hash__(self) -> int:  #130 (line in Coconut source)
        return hash((type(self), self.args))  #130 (line in Coconut source)


    def __str__(self) -> str:  #132 (line in Coconut source)
        return f"{type(self).__name__} {self.args[0]!r}"  #132 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #132 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #132 (line in Coconut source)

class CRC32Mismatch(ZipException):  #135 (line in Coconut source)
    """CRC32Mismatch :: FilePath -> ZipException -- the file was damaged"""  #136 (line in Coconut source)


class UnsafePath(ZipException):  #139 (line in Coconut source)
    """UnsafePath :: FilePath -> ZipException -- it's outside of the destination"""  #140 (line in Coconut source)


class CannotWriteEncryptedEntry(ZipException):  #143 (line in Coconut source)
    """CannotWriteEncryptedEntry :: FilePath -> ZipException"""  #144 (line in Coconut source)


class Zip64NotSupported(ZipException):  #147 (line in Coconut source)
    """Zip64NotSupported :: String -> ZipException"""  #148 (line in Coconut source)


# Archives:

#: emptyArchive :: Archive
emptyArchive = Archive([])  #154 (line in Coconut source)


def _parts(path: str) -> T.List[str]:  #157 (line in Coconut source)
    return [part for part in path.replace(_os.sep, "/").split("/") if part and part != "."]  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #157 (line in Coconut source)


def _normalized(path: str) -> str:  #161 (line in Coconut source)
    """A path as it's written in an archive, relative and with /s."""  #162 (line in Coconut source)
    return "/".join(_parts(path)) + "/" * (path.endswith(("/", _os.sep)) and bool(_parts(path)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normalized)  #161 (line in Coconut source)


def filesInArchive(archive: Archive) -> T.List[str]:  #166 (line in Coconut source)
    """
    filesInArchive :: Archive -> [FilePath]
    """  #169 (line in Coconut source)
    return [entry.eRelativePath for entry in archive.zEntries]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filesInArchive)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def deleteEntryFromArchive(path: str, archive: Archive) -> Archive:  #173 (line in Coconut source)
    """
    deleteEntryFromArchive :: FilePath -> Archive -> Archive
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(archive._replace)(zEntries=[  #177 (line in Coconut source)
        entry  #178 (line in Coconut source)
        for entry in archive.zEntries  #179 (line in Coconut source)
        if _normalized(entry.eRelativePath) != _normalized(path)])  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteEntryFromArchive)  #173 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def addEntryToArchive(entry: Entry, archive: Archive) -> Archive:  #184 (line in Coconut source)
    """
    addEntryToArchive :: Entry -> Archive -> Archive
    -- instead of any other entry with the same path
    """  #188 (line in Coconut source)
    _coconut_where_others_0 = deleteEntryFromArchive(entry.eRelativePath, archive)  #190 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_others_0._replace)(zEntries=[entry, *_coconut_where_others_0.zEntries])  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEntryToArchive)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def findEntryByPath(path: str, archive: Archive) -> Maybe[Entry]:  #193 (line in Coconut source)
    """
    findEntryByPath :: FilePath -> Archive -> Maybe Entry
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([  #197 (line in Coconut source)
        entry  #198 (line in Coconut source)
        for entry in archive.zEntries  #199 (line in Coconut source)
        if _normalized(entry.eRelativePath) == _normalized(path)])  #200 (line in Coconut source)


# Entries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findEntryByPath)  #193 (line in Coconut source)


if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def _decompressed(method: CompressionMethod, contents: bytes) -> bytes:  #207 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #207 (line in Coconut source)
            if _coconut.isinstance(method, Deflate) or _coconut.isinstance(method, NoCompression):  #207 (line in Coconut source)
                pass  #207 (line in Coconut source)
            else:  #207 (line in Coconut source)
                _coconut.match_must_be_total(method)  #207 (line in Coconut source)
        if _coconut.isinstance(method, Deflate):  #209 (line in Coconut source)
            return decompress(contents)  #209 (line in Coconut source)
        if _coconut.isinstance(method, NoCompression):  #210 (line in Coconut source)
            return contents  #210 (line in Coconut source)


        raise _coconut.NotImplementedError  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('1 method, contents', {"method": 'CompressionMethod', "contents": 'bytes', "return": 'bytes'})  #207 (line in Coconut source)
    def _decompressed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #207 (line in Coconut source)
        if not _coconut_match_check_0:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("contents" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contents")  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Deflate):  #209 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Deflate and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Deflate, 'Deflate', 0)  #209 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_temp_1  #209 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #209 (line in Coconut source)

                return _coconut_tail_call_of(decompress)(contents)  #209 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("contents" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #210 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("contents")  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, NoCompression):  #210 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is NoCompression and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, NoCompression, 'NoCompression', 0)  #210 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_match_temp_4  #210 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #210 (line in Coconut source)

                return contents  #210 (line in Coconut source)



        if _coconut_match_check_0 is False:  #207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decompressed', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)




@_coconut_tco  #213 (line in Coconut source)
def fromEntry(entry: Entry) -> bytes:  #213 (line in Coconut source)
    """
    fromEntry :: Entry -> ByteString
    -- what's in an entry that isn't encrypted
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(_decompressed)(entry.eCompressionMethod, entry.eCompressedData)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEntry)  #213 (line in Coconut source)


def isEncryptedEntry(entry: Entry) -> bool:  #221 (line in Coconut source)
    """
    isEncryptedEntry :: Entry -> Bool
    """  #224 (line in Coconut source)
    return (_coconut.isinstance)(entry.eEncryptionMethod, PKWAREEncryption)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEncryptedEntry)  #221 (line in Coconut source)


def toEntry(path: str, modtime: int, contents: bytes) -> Entry:  #228 (line in Coconut source)
    """
    toEntry :: FilePath -> Integer -> ByteString -> Entry
    -- an entry whose path, time, and contents are these. It's only compressed
    --  if that makes it smaller
    """  #233 (line in Coconut source)
    if len(contents) >= 0xFFFFFFFF:  #234 (line in Coconut source)
        raise Zip64NotSupported(f"{path}: entry of 4GB or more requires ZIP64")  #235 (line in Coconut source)
    compressed = compress(contents)  #236 (line in Coconut source)
    is_smaller = len(compressed) < len(contents)  #237 (line in Coconut source)
    data_ = compressed if is_smaller else contents  #238 (line in Coconut source)
    return Entry(  #239 (line in Coconut source)
        eRelativePath=_normalized(path),  #240 (line in Coconut source)
        eCompressionMethod=Deflate() if is_smaller else NoCompression(),  #241 (line in Coconut source)
        eEncryptionMethod=NoEncryption(),  #242 (line in Coconut source)
        eLastModified=modtime,  #243 (line in Coconut source)
        eCRC32=_zlib.crc32(contents),  #244 (line in Coconut source)
        eCompressedSize=len(data_),  #245 (line in Coconut source)
        eUncompressedSize=len(contents),  #246 (line in Coconut source)
        eExtraField=b"",  #247 (line in Coconut source)
        eFileComment=b"",  #248 (line in Coconut source)
        eVersionMadeBy=0,  #249 (line in Coconut source)
        eInternalFileAttributes=0,  #250 (line in Coconut source)
        eExternalFileAttributes=0,  #251 (line in Coconut source)
        eCompressedData=data_)  #252 (line in Coconut source)


# PKWARE's encryption:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEntry)  #228 (line in Coconut source)


def _crc_step(x: int) -> int:  #259 (line in Coconut source)
    return x >> 1 ^ 0xEDB88320 if x & 1 else x >> 1  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crc_step)  #259 (line in Coconut source)


_CRC_TABLE = [_coconut_iter_getitem(iterate(_crc_step, n), 8) for n in range(256)]  #262 (line in Coconut source)

if TYPE_CHECKING:  #264 (line in Coconut source)
    _Keys = _coconut.TypeAliasType("_Keys", '(_coconut.typing.Tuple[int, int, int])')  # type: _coconut.typing.TypeAlias  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    _Keys = _coconut_type_alias('_Keys', '(_coconut.typing.Tuple[int, int, int])', _coconut.globals())  #264 (line in Coconut source)



def _crc_byte(key: int, byte: int) -> int:  #267 (line in Coconut source)
    return key >> 8 ^ _CRC_TABLE[(key ^ byte) & 0xFF]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_crc_byte)  #267 (line in Coconut source)


def _next_keys(keys: _Keys, byte: int) -> _Keys:  #270 (line in Coconut source)
    a, b, c = keys  #271 (line in Coconut source)
    new_a = _crc_byte(a, byte)  #272 (line in Coconut source)
    new_b = ((b + (new_a & 0xFF)) * 134775813 + 1) & 0xFFFFFFFF  #273 (line in Coconut source)
    return (new_a, new_b, _crc_byte(c, new_b >> 24))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_keys)  #270 (line in Coconut source)


def _decrypted_byte(before: (_coconut.typing.Tuple[_Keys, int]), byte: int) -> (_coconut.typing.Tuple[_Keys, int]):  #277 (line in Coconut source)
    keys, _ = before  #278 (line in Coconut source)
    x = keys[2] | 2  #279 (line in Coconut source)
    out = byte ^ x * (x ^ 1) >> 8 & 0xFF  #280 (line in Coconut source)
    return (_next_keys(keys, out), out)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decrypted_byte)  #277 (line in Coconut source)


def _decrypted(password: str, contents: bytes) -> bytes:  #284 (line in Coconut source)
    keys: _Keys = reduce(  #285 (line in Coconut source)
        _next_keys, password.encode(), (0x12345678, 0x23456789, 0x34567890))  #286 (line in Coconut source)
    return bytes((out for _, out in _coconut_iter_getitem(scan(_decrypted_byte, contents, (keys, 0)), _coconut.slice(1, None))))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decrypted)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def fromEncryptedEntry(password: str, entry: Entry) -> Maybe[bytes]:  #291 (line in Coconut source)
    """
    fromEncryptedEntry :: String -> Entry -> Maybe ByteString
    -- what's in an entry, or Nothing if that isn't its password. (One in 256
    --  wrong passwords isn't noticed, and gives something else)
    """  #296 (line in Coconut source)
    _coconut_case_match_to_0 = entry.eEncryptionMethod  #297 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #298 (line in Coconut source)
    if TYPE_CHECKING:  #298 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #298 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, NoEncryption):  #298 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NoEncryption and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, NoEncryption, 'NoEncryption', 0)  #298 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #298 (line in Coconut source)
            _coconut_case_match_check_0 = True  #298 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #298 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromEntry(entry))  #299 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #300 (line in Coconut source)
        if TYPE_CHECKING:  #300 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #300 (line in Coconut source)
            _coconut_match_set_name_check = _coconut.unmatched  #300 (line in Coconut source)
            check = _coconut.unmatched  #300 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PKWAREEncryption):  #300 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is PKWAREEncryption and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, PKWAREEncryption, 'PKWAREEncryption', 1)  #300 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #300 (line in Coconut source)
                _coconut_match_set_name_check = _coconut_match_temp_7[0]  #300 (line in Coconut source)
                _coconut_case_match_check_0 = True  #300 (line in Coconut source)
        if _coconut_case_match_check_0:  #300 (line in Coconut source)
            check = _coconut_match_set_name_check  #300 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #300 (line in Coconut source)
            contents = _decrypted(password, entry.eCompressedData)  #301 (line in Coconut source)
            is_right = len(contents) >= 12 and contents[11] == check  #302 (line in Coconut source)
            if is_right:  #305 (line in Coconut source)
                return _coconut_tail_call_of(Just)(_decompressed(entry.eCompressionMethod, contents[12:]))  #304 (line in Coconut source)
            return nothing  #306 (line in Coconut source)


    # Times, which archives have to the nearest two seconds, from 1980 to 2107:


    if _coconut_case_match_check_0 is False:  #297 (line in Coconut source)
        if TYPE_CHECKING:  #297 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #297 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, NoEncryption) or _coconut.isinstance(_coconut_case_match_to_0, PKWAREEncryption):  #297 (line in Coconut source)
                _coconut.match_already_handled()  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #297 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #297 (line in Coconut source)
            assert not _coconut.isinstance(entry.eEncryptionMethod, (NoEncryption, PKWAREEncryption))  #297 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEncryptedEntry)  #291 (line in Coconut source)


def _to_dos(epoch: int) -> (_coconut.typing.Tuple[int, int]):  #313 (line in Coconut source)
    """A time and a date, as they're written."""  #314 (line in Coconut source)
    t = _time.gmtime(max(315532800, min(epoch, 4354819198)))  #315 (line in Coconut source)
    return (  #316 (line in Coconut source)
        t.tm_sec // 2 | t.tm_min << 5 | t.tm_hour << 11,  #317 (line in Coconut source)
        t.tm_mday | t.tm_mon << 5 | t.tm_year - 1980 << 9)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_dos)  #313 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def _from_dos(time: int, date: int) -> int:  #322 (line in Coconut source)
    year = 1980 + (date >> 9)  #323 (line in Coconut source)
    month = max(1, min(date >> 5 & 0xF, 12))  #324 (line in Coconut source)
    day = max(1, min(date & 0x1F, _calendar.monthrange(year, month)[1]))  #325 (line in Coconut source)
    return _coconut_tail_call_of(_calendar.timegm)(  #326 (line in Coconut source)
        (year, month, day, time >> 11, time >> 5 & 0x3F, 2 * (time & 0x1F)))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_dos)  #322 (line in Coconut source)


def _zone(epoch: float) -> int:  #331 (line in Coconut source)
    """How far local time is ahead of UTC, at some time."""  #332 (line in Coconut source)
    return _time.localtime(epoch).tm_gmtoff  #333 (line in Coconut source)


# Writing archives:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zone)  #331 (line in Coconut source)


_LOCAL = _struct.Struct("<4s5H3I2H")  #338 (line in Coconut source)
_CENTRAL = _struct.Struct("<4s6H3I5H2I")  #339 (line in Coconut source)
_END = _struct.Struct("<4s4H2IH")  #340 (line in Coconut source)

#: the flag for names that are in UTF-8
_UTF8 = 0x800  #343 (line in Coconut source)


if TYPE_CHECKING:  #346 (line in Coconut source)
    def _method_code(method: CompressionMethod) -> int:  #346 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #346 (line in Coconut source)
            if _coconut.isinstance(method, NoCompression) or _coconut.isinstance(method, Deflate):  #346 (line in Coconut source)
                pass  #346 (line in Coconut source)
            else:  #346 (line in Coconut source)
                _coconut.match_must_be_total(method)  #346 (line in Coconut source)
        if _coconut.isinstance(method, NoCompression):  #348 (line in Coconut source)
            return 0  #348 (line in Coconut source)
        if _coconut.isinstance(method, Deflate):  #349 (line in Coconut source)
            return 8  #349 (line in Coconut source)


        raise _coconut.NotImplementedError  #346 (line in Coconut source)
else:  #346 (line in Coconut source)
    @_coconut_match_params('1 method', {"method": 'CompressionMethod', "return": 'int'})  #346 (line in Coconut source)
    def _method_code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        if not _coconut_match_check_1:  #348 (line in Coconut source)
            if _coconut_match_args_len == 1:  #348 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #348 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, NoCompression):  #348 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is NoCompression and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, NoCompression, 'NoCompression', 0)  #348 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_1 = True  #348 (line in Coconut source)
            if _coconut_match_check_1:  #348 (line in Coconut source)

                return 0  #348 (line in Coconut source)

        if not _coconut_match_check_1:  #349 (line in Coconut source)
            if _coconut_match_args_len == 1:  #349 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Deflate):  #349 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Deflate and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Deflate, 'Deflate', 0)  #349 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_1 = True  #349 (line in Coconut source)
            if _coconut_match_check_1:  #349 (line in Coconut source)

                return 8  #349 (line in Coconut source)



        if _coconut_match_check_1 is False:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _method_code', _coconut_match_args, _coconut_match_kwargs)  #346 (line in Coconut source)




@_coconut_tco  #352 (line in Coconut source)
def _path_bytes(entry: Entry) -> bytes:  #352 (line in Coconut source)
    return _coconut_tail_call_of(_normalized(entry.eRelativePath).encode)("utf-8", "surrogateescape")  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_bytes)  #352 (line in Coconut source)


def _common(entry: Entry) -> T.List[int]:  #356 (line in Coconut source)
    """What an entry has in both of its headers."""  #357 (line in Coconut source)
    return [  #358 (line in Coconut source)
        20,  # (the version that's needed: 2.0)  #359 (line in Coconut source)
        _UTF8,  #360 (line in Coconut source)
        _method_code(entry.eCompressionMethod),  #361 (line in Coconut source)
        *_to_dos(entry.eLastModified),  #362 (line in Coconut source)
        entry.eCRC32,  #363 (line in Coconut source)
        entry.eCompressedSize,  #364 (line in Coconut source)
        entry.eUncompressedSize,  #365 (line in Coconut source)
        len(_path_bytes(entry)),  #366 (line in Coconut source)
        len(entry.eExtraField)]  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #356 (line in Coconut source)


def _local_file(entry: Entry) -> bytes:  #371 (line in Coconut source)
    return b"".join([  #372 (line in Coconut source)
        _LOCAL.pack(b"PK\3\4", *_common(entry)),  #373 (line in Coconut source)
        _path_bytes(entry),  #374 (line in Coconut source)
        entry.eExtraField,  #375 (line in Coconut source)
        entry.eCompressedData])  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_file)  #371 (line in Coconut source)


def _central_header(entry: Entry, offset: int) -> bytes:  #380 (line in Coconut source)
    return b"".join([  #381 (line in Coconut source)
        _CENTRAL.pack(  #382 (line in Coconut source)
            b"PK\1\2",  #383 (line in Coconut source)
            entry.eVersionMadeBy,  #384 (line in Coconut source)
            *_common(entry),  #385 (line in Coconut source)
            len(entry.eFileComment),  #386 (line in Coconut source)
            0,  # (the number of a disk)  #387 (line in Coconut source)
            entry.eInternalFileAttributes,  #388 (line in Coconut source)
            entry.eExternalFileAttributes,  #389 (line in Coconut source)
            offset),  #390 (line in Coconut source)
        _path_bytes(entry),  #392 (line in Coconut source)
        entry.eExtraField,  #393 (line in Coconut source)
        entry.eFileComment])  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_central_header)  #380 (line in Coconut source)


def fromArchive(archive: Archive) -> bytes:  #398 (line in Coconut source)
    """
    fromArchive :: Archive -> ByteString
    """  #401 (line in Coconut source)
    if len(archive.zEntries) >= 0xFFFF:  #402 (line in Coconut source)
        raise Zip64NotSupported("65535 or more entries require ZIP64")  #403 (line in Coconut source)
    files = list(map(_local_file, archive.zEntries))  #404 (line in Coconut source)
    *offsets, end = scan((_coconut.operator.add), map(len, files), 0)  #405 (line in Coconut source)
    if end >= 0xFFFFFFFF:  #406 (line in Coconut source)
        raise Zip64NotSupported("archive of 4GB or more requires ZIP64")  #407 (line in Coconut source)
    headers = b"".join(map(_central_header, archive.zEntries, offsets))  #408 (line in Coconut source)
    signature = b"".join(  #409 (line in Coconut source)
        (_struct.pack("<4sH", b"PK\5\5", len(signed)) + signed  #410 (line in Coconut source)
        for signed in maybeToList(archive.zSignature)))  #411 (line in Coconut source)
    count_ = len(files)  #413 (line in Coconut source)
    last = _END.pack(  #414 (line in Coconut source)
        b"PK\5\6", 0, 0, count_, count_, len(headers), end, len(archive.zComment))  #415 (line in Coconut source)
    return b"".join([*files, headers, signature, last, archive.zComment])  #417 (line in Coconut source)


# Reading archives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArchive)  #398 (line in Coconut source)


class _NotAnArchive(Exception):  #423 (line in Coconut source)
    """Something that's wrong with an archive."""  #424 (line in Coconut source)


def _checked(is_right: bool, message: str) -> None:  #427 (line in Coconut source)
    if not is_right:  #428 (line in Coconut source)
        raise _NotAnArchive(message)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #427 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _find_end(contents: bytes, before: int) -> int:  #432 (line in Coconut source)
    """Where the last part is, which has a comment that goes on to the end."""  #433 (line in Coconut source)
    while True:  #432 (line in Coconut source)
        found = contents.rfind(b"PK\5\6", 0, before)  #434 (line in Coconut source)
        _checked(found >= 0, "Did not find end of central directory signature")  #435 (line in Coconut source)
        is_end = (  #436 (line in Coconut source)
            found + _END.size <= len(contents)  #437 (line in Coconut source)
            and found + _END.size + _END.unpack_from(contents, found)[-1] <= len(contents))  #438 (line in Coconut source)
        if is_end:  #440 (line in Coconut source)
            return found  #440 (line in Coconut source)
        try:  #440 (line in Coconut source)
            _coconut_tre_check_0 = _find_end is _coconut_recursive_func_0  #440 (line in Coconut source)
        except _coconut.NameError:  #440 (line in Coconut source)
            _coconut_tre_check_0 = False  #440 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #440 (line in Coconut source)
            (contents, before,) = (contents, found + 3,)  #440 (line in Coconut source)
            continue  #440 (line in Coconut source)
        else:  #440 (line in Coconut source)
            return _coconut_tail_call_of(_find_end)(contents, found + 3)  #440 (line in Coconut source)
        return None  #432 (line in Coconut source)


_coconut_recursive_func_0 = _find_end  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_end)  #432 (line in Coconut source)


if TYPE_CHECKING:  #443 (line in Coconut source)
    def _method(code: int) -> CompressionMethod:  #443 (line in Coconut source)

        if code == 0:  #445 (line in Coconut source)
            return NoCompression()  #445 (line in Coconut source)
        if code == 8:  #446 (line in Coconut source)
            return Deflate()  #446 (line in Coconut source)
        raise _NotAnArchive(f"Unknown compression method {code}")  #448 (line in Coconut source)


else:  #443 (line in Coconut source)
    @_coconut_match_params('0 code', {"code": 'int', "return": 'CompressionMethod'})  #443 (line in Coconut source)
    def _method(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #443 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #443 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #443 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #443 (line in Coconut source)
        if not _coconut_match_check_2:  #445 (line in Coconut source)
            if _coconut_match_args_len == 1:  #445 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #445 (line in Coconut source)
                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                        _coconut_match_check_2 = True  #445 (line in Coconut source)
            if _coconut_match_check_2:  #445 (line in Coconut source)

                return NoCompression()  #445 (line in Coconut source)

        if not _coconut_match_check_2:  #446 (line in Coconut source)
            if _coconut_match_args_len == 1:  #446 (line in Coconut source)
                if _coconut_match_args[0] == 8:  #446 (line in Coconut source)
                    if not _coconut_match_kwargs:  #446 (line in Coconut source)
                        _coconut_match_check_2 = True  #446 (line in Coconut source)
            if _coconut_match_check_2:  #446 (line in Coconut source)

                return Deflate()  #446 (line in Coconut source)

        if not _coconut_match_check_2:  #447 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #447 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_12  #447 (line in Coconut source)
                if not _coconut_match_kwargs:  #447 (line in Coconut source)
                    _coconut_match_check_2 = True  #447 (line in Coconut source)
            if _coconut_match_check_2:  #447 (line in Coconut source)
                code = _coconut_match_set_name_code  #447 (line in Coconut source)

                raise _NotAnArchive(f"Unknown compression method {code}")  #448 (line in Coconut source)



        if _coconut_match_check_2 is False:  #443 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _method', _coconut_match_args, _coconut_match_kwargs)  #443 (line in Coconut source)




def _encryption(flags: int, crc: int, time: int) -> EncryptionMethod:  #451 (line in Coconut source)
    if not flags & 1:  #452 (line in Coconut source)
        return NoEncryption()  #453 (line in Coconut source)
    _checked(not flags & 0x40, "Strong encryption is not supported")  #454 (line in Coconut source)
    return PKWAREEncryption(time >> 8 if flags & 8 else crc >> 24)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encryption)  #451 (line in Coconut source)


def _contents_at(contents: bytes, start: int, size: int) -> bytes:  #458 (line in Coconut source)
    """What a file has, whose own header is at start."""  #459 (line in Coconut source)
    _checked(  #460 (line in Coconut source)
        contents[start:start + 4] == b"PK\3\4" and start + _LOCAL.size <= len(  #461 (line in Coconut source)
            contents),  #462 (line in Coconut source)
        f"Unable to find data at offset {start}")  #464 (line in Coconut source)
    *_, path_size, extra_size = _LOCAL.unpack_from(contents, start)  #466 (line in Coconut source)
    data_at = start + _LOCAL.size + path_size + extra_size  #467 (line in Coconut source)
    _checked(data_at + size <= len(contents), "not enough bytes")  #468 (line in Coconut source)
    return contents[data_at:data_at + size]  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents_at)  #458 (line in Coconut source)


def _entry_at(contents: bytes, shift: int, at: int) -> (_coconut.typing.Tuple[Entry, int]):  #472 (line in Coconut source)
    """The entry whose header is at a place, and where the next one is."""  #473 (line in Coconut source)
    _checked(at + _CENTRAL.size <= len(contents), "not enough bytes")  #474 (line in Coconut source)
    (  #475 (line in Coconut source)
        _, made_by, needed, flags, method, time, date, crc, size, full_size,  #476 (line in Coconut source)
        path_size, extra_size, comment_size, _, internal, external, offset,  #477 (line in Coconut source)
        ) = _CENTRAL.unpack_from(contents, at)  #478 (line in Coconut source)
    _checked(needed & 0xFF <= 20, "This archive requires zip >= 2.0 to extract.")  #479 (line in Coconut source)
    _checked(size != 0xFFFFFFFF, "Can't read ZIP64 archive.")  #480 (line in Coconut source)
    path_at = at + _CENTRAL.size  #481 (line in Coconut source)
    extra_at = path_at + path_size  #482 (line in Coconut source)
    comment_at = extra_at + extra_size  #483 (line in Coconut source)
    path = contents[path_at:extra_at]  #484 (line in Coconut source)
    entry = Entry(  #485 (line in Coconut source)
        eRelativePath=path.decode("utf-8", "replace") if flags & _UTF8 else path.decode(  #486 (line in Coconut source)
            "cp437"),  #487 (line in Coconut source)
        eCompressionMethod=_method(method),  #489 (line in Coconut source)
        eEncryptionMethod=_encryption(flags, crc, time),  #490 (line in Coconut source)
        eLastModified=_from_dos(time, date),  #491 (line in Coconut source)
        eCRC32=crc,  #492 (line in Coconut source)
        eCompressedSize=size,  #493 (line in Coconut source)
        eUncompressedSize=full_size,  #494 (line in Coconut source)
        eExtraField=contents[extra_at:comment_at],  #495 (line in Coconut source)
        eFileComment=contents[comment_at:comment_at + comment_size],  #496 (line in Coconut source)
        eVersionMadeBy=made_by,  #497 (line in Coconut source)
        eInternalFileAttributes=internal,  #498 (line in Coconut source)
        eExternalFileAttributes=external,  #499 (line in Coconut source)
        eCompressedData=_contents_at(contents, shift + offset, size))  #500 (line in Coconut source)
    return (entry, comment_at + comment_size)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry_at)  #472 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def _signature_at(contents: bytes, at: int) -> Maybe[bytes]:  #505 (line in Coconut source)
    if contents[at:at + 4] != b"PK\5\5":  #506 (line in Coconut source)
        return nothing  #507 (line in Coconut source)
    size = int.from_bytes(contents[at + 4:at + 6], "little")  #508 (line in Coconut source)
    return _coconut_tail_call_of(Just)(contents[at + 6:at + 6 + size])  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signature_at)  #505 (line in Coconut source)


def _archive_in(contents: bytes) -> Archive:  #512 (line in Coconut source)
    end = _find_end(contents, len(contents))  #513 (line in Coconut source)
    *_, count_, size, start, comment_size = _END.unpack_from(contents, end)  #514 (line in Coconut source)
    # (a program that extracts the archive can be before it)
    shift = (  #516 (line in Coconut source)
        0  #517 (line in Coconut source)
        if contents[start:start + 4] in (b"PK\1\2", b"PK\5\6")  #518 (line in Coconut source)
        else end - size - start)  #519 (line in Coconut source)

    def step(place: (_coconut.typing.Tuple[int, int])) -> T.Any:  #522 (line in Coconut source)
        left, at = place  #523 (line in Coconut source)
        if not left:  #524 (line in Coconut source)
            return None  #525 (line in Coconut source)
        _checked(contents[at:at + 4] == b"PK\1\2", "Did not find an entry's header")  #526 (line in Coconut source)
        entry, after = _entry_at(contents, shift, at)  #527 (line in Coconut source)
        return ((entry, after), (left - 1, after))  #528 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T})  #522 (line in Coconut source)


    found: T.List[(_coconut.typing.Tuple[Entry, int])] = list(unfold(step, (count_, shift + start)))  #530 (line in Coconut source)
    comment_at = end + _END.size  #531 (line in Coconut source)
    return Archive(  #532 (line in Coconut source)
        [entry for entry, _ in found],  #533 (line in Coconut source)
        _signature_at(contents, found[-1][1] if found else shift + start),  #534 (line in Coconut source)
        contents[comment_at:comment_at + comment_size])  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_archive_in)  #512 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def toArchiveOrFail(contents: bytes) -> Either[str, Archive]:  #539 (line in Coconut source)
    """
    toArchiveOrFail :: ByteString -> Either String Archive
    """  #542 (line in Coconut source)
    try:  #543 (line in Coconut source)
        return Right(_archive_in(contents))  #544 (line in Coconut source)
    except _NotAnArchive as problem:  #545 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(problem))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toArchiveOrFail)  #539 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def toArchive(contents: bytes) -> Archive:  #549 (line in Coconut source)
    """
    toArchive :: ByteString -> Archive
    -- raises an error if it isn't one
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(either)(error, ident, toArchiveOrFail(contents))  #554 (line in Coconut source)


# Links:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toArchive)  #549 (line in Coconut source)


def entryCMode(entry: Entry) -> int:  #560 (line in Coconut source)
    """
    entryCMode :: Entry -> CMode
    -- the entry's type and permissions, if it was made on Unix
    """  #564 (line in Coconut source)
    return entry.eExternalFileAttributes >> 16  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entryCMode)  #560 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def isEntrySymbolicLink(entry: Entry) -> bool:  #568 (line in Coconut source)
    """
    isEntrySymbolicLink :: Entry -> Bool
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(_stat.S_ISLNK)(entryCMode(entry))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEntrySymbolicLink)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def symbolicLinkEntryTarget(entry: Entry) -> Maybe[str]:  #575 (line in Coconut source)
    """
    symbolicLinkEntryTarget :: Entry -> Maybe FilePath
    -- what an entry is a link to
    """  #579 (line in Coconut source)
    if isEntrySymbolicLink(entry):  #582 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fromEntry(entry).decode("utf-8", "surrogateescape"))  #581 (line in Coconut source)
    return nothing  #583 (line in Coconut source)


# Reading files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbolicLinkEntryTarget)  #575 (line in Coconut source)


def _said(opts: _coconut.typing.Sequence[ZipOption], message: str) -> None:  #590 (line in Coconut source)
    if OptVerbose() in opts:  #591 (line in Coconut source)
        print(message, file=_sys.stderr)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_said)  #590 (line in Coconut source)


if TYPE_CHECKING:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    def _located(path: str, opts: _coconut.typing.Sequence[ZipOption]) -> str:  #595 (line in Coconut source)
        """Where a path goes in an archive."""  #595 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #598 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) >= 1 and _coconut.bool():  #598 (line in Coconut source)
            _coconut_case_item_0 = opts[0]  # pyright: ignore[reportGeneralTypeIssues]  #598 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, OptLocation)  #598 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0.append, _coconut.bool) and _coconut_case_item_0.append is True  #598 (line in Coconut source)
            _coconut_case_location_0 = _coconut_case_item_0.path  #598 (line in Coconut source)
            return _os.path.join(_coconut_case_location_0, path)  #598 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #599 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) >= 1 and _coconut.bool():  #599 (line in Coconut source)
            _coconut_case_item_1 = opts[0]  # pyright: ignore[reportGeneralTypeIssues]  #599 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, OptLocation)  #599 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1.append, _coconut.bool) and _coconut_case_item_1.append is False  #599 (line in Coconut source)
            _coconut_case_location_1 = _coconut_case_item_1.path  #599 (line in Coconut source)
            return _os.path.join(  #599 (line in Coconut source)
                _coconut_case_location_1, _os.path.basename(path))  #600 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #602 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) >= 1:  #602 (line in Coconut source)
            rest = _coconut.list(opts)[1:]  #602 (line in Coconut source)
            return _located(path, rest)  #602 (line in Coconut source)
        return path  #603 (line in Coconut source)


else:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    @_coconut_match_params('2 path, opts', {"path": 'str', "opts": '_coconut.typing.Sequence[ZipOption]', "return": 'str'})  #595 (line in Coconut source)
    def _located(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #595 (line in Coconut source)
        """Where a path goes in an archive."""  #595 (line in Coconut source)
        while True:  #595 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #595 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #595 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #595 (line in Coconut source)
            if not _coconut_match_check_3:  #598 (line in Coconut source)
                if not TYPE_CHECKING:  #598 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #598 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #598 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #598 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_args[0]  #598 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1]  #598 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1):  #598 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #598 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, OptLocation):  #598 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is OptLocation and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, OptLocation, 'OptLocation', 2)  #598 (line in Coconut source)
                                if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[1] is True):  #598 (line in Coconut source)
                                    _coconut_match_set_name_location = _coconut_match_temp_15[0]  #598 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #598 (line in Coconut source)
                                        _coconut_match_check_3 = True  #598 (line in Coconut source)
                    if _coconut_match_check_3:  #598 (line in Coconut source)
                        path = _coconut_match_set_name_path  #598 (line in Coconut source)
                        location = _coconut_match_set_name_location  #598 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #598 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(path, [OptLocation(location, True)] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #598 (line in Coconut source)

                        return _coconut_tail_call_of(_os.path.join)(location, path)  #598 (line in Coconut source)

            if not _coconut_match_check_3:  #599 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #599 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #599 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_args[0]  #599 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[1]  #599 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) >= 1):  #599 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #599 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, OptLocation):  #599 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is OptLocation and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, OptLocation, 'OptLocation', 2)  #599 (line in Coconut source)
                                if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_18[1] is False):  #599 (line in Coconut source)
                                    _coconut_match_set_name_location = _coconut_match_temp_18[0]  #599 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #599 (line in Coconut source)
                                        _coconut_match_check_3 = True  #599 (line in Coconut source)
                    if _coconut_match_check_3:  #599 (line in Coconut source)
                        path = _coconut_match_set_name_path  #599 (line in Coconut source)
                        location = _coconut_match_set_name_location  #599 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #599 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(path, [OptLocation(location, False)] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #599 (line in Coconut source)

                        return _coconut_tail_call_of(_os.path.join)(  #599 (line in Coconut source)
                            location, _os.path.basename(path))  #600 (line in Coconut source)

            if not _coconut_match_check_3:  #602 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #602 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #602 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_args[0]  #602 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[1]  #602 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) >= 1):  #602 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut.list(_coconut_match_temp_19)[1:]  #602 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_20  #602 (line in Coconut source)
                            if not _coconut_match_kwargs:  #602 (line in Coconut source)
                                _coconut_match_check_3 = True  #602 (line in Coconut source)
                    if _coconut_match_check_3:  #602 (line in Coconut source)
                        path = _coconut_match_set_name_path  #602 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #602 (line in Coconut source)
                        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #602 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(path, [_] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #602 (line in Coconut source)

                        try:  #602 (line in Coconut source)
                            _coconut_tre_check_0 = _located is _coconut_recursive_func_1  #602 (line in Coconut source)
                        except _coconut.NameError:  #602 (line in Coconut source)
                            _coconut_tre_check_0 = False  #602 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #602 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (path, rest,), {}  #602 (line in Coconut source)
                            continue  #602 (line in Coconut source)
                        else:  #602 (line in Coconut source)
                            return _coconut_tail_call_of(_located)(path, rest)  #602 (line in Coconut source)


            if not _coconut_match_check_3:  #603 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #603 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #603 (line in Coconut source)
                    if not _coconut_match_kwargs:  #603 (line in Coconut source)
                        _coconut_match_check_3 = True  #603 (line in Coconut source)
                if _coconut_match_check_3:  #603 (line in Coconut source)
                    path = _coconut_match_set_name_path  #603 (line in Coconut source)

                    return path  #603 (line in Coconut source)



            if _coconut_match_check_3 is False:  #595 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _located', _coconut_match_args, _coconut_match_kwargs)  #595 (line in Coconut source)
            return None  #595 (line in Coconut source)

    _coconut_recursive_func_1 = _located  #595 (line in Coconut source)



def _read_file(path: str) -> bytes:  #606 (line in Coconut source)
    with open(path, "rb") as file:  #607 (line in Coconut source)
        return file.read()  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #606 (line in Coconut source)


def _read_entry(opts: _coconut.typing.Sequence[ZipOption], path: str) -> Entry:  #611 (line in Coconut source)
    status = _os.lstat(path)  #612 (line in Coconut source)
    is_link = _stat.S_ISLNK(status.st_mode)  #613 (line in Coconut source)
    is_directory = not is_link and _os.path.isdir(path)  #614 (line in Coconut source)
    whole = path + "/" if is_directory and not path.endswith("/") else path  #615 (line in Coconut source)
    contents = (  #616 (line in Coconut source)
        _os.fsencode(_os.readlink(path))  #617 (line in Coconut source)
        if is_link  #618 (line in Coconut source)
        else b""  #619 (line in Coconut source)
        if is_directory  #620 (line in Coconut source)
        else _read_file(path))  #621 (line in Coconut source)
    modified = int(status.st_mtime // 1)  #623 (line in Coconut source)
    entry = toEntry(_located(whole, opts), modified + _zone(modified), contents)._replace(  #624 (line in Coconut source)
        eExternalFileAttributes=status.st_mode << 16,  #625 (line in Coconut source)
        eVersionMadeBy=0x0300)  #626 (line in Coconut source)
    _said(opts, f"  adding: {entry.eRelativePath} ({_ratio(entry)})")  #628 (line in Coconut source)
    return entry  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_entry)  #611 (line in Coconut source)


def _ratio(entry: Entry) -> str:  #632 (line in Coconut source)
    """How an entry is compressed, and what that saves."""  #633 (line in Coconut source)
    saved = (  #634 (line in Coconut source)
        1 - entry.eCompressedSize / entry.eUncompressedSize  #635 (line in Coconut source)
        if entry.eUncompressedSize  #636 (line in Coconut source)
        else 0)  #637 (line in Coconut source)
    _coconut_case_match_to_1 = entry.eCompressionMethod  #639 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #640 (line in Coconut source)
    if TYPE_CHECKING:  #640 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #640 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Deflate):  #640 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Deflate and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, Deflate, 'Deflate', 0)  #640 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #640 (line in Coconut source)
            _coconut_case_match_check_1 = True  #640 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #640 (line in Coconut source)
        return f"deflated {saved:.0%}"  #640 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #641 (line in Coconut source)
        if TYPE_CHECKING:  #641 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #641 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, NoCompression):  #641 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is NoCompression and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, NoCompression, 'NoCompression', 0)  #641 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #641 (line in Coconut source)
                _coconut_case_match_check_1 = True  #641 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #641 (line in Coconut source)
            return f"stored {saved:.0%}"  #641 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #639 (line in Coconut source)
        if TYPE_CHECKING:  #639 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #639 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Deflate) or _coconut.isinstance(_coconut_case_match_to_1, NoCompression):  #639 (line in Coconut source)
                _coconut.match_already_handled()  #639 (line in Coconut source)
            else:  #639 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #639 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #639 (line in Coconut source)

    raise _coconut_MatchError('return match entry.eCompressionMethod:', _coconut_case_match_to_1)  #639 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #632 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def readEntry(opts: _coconut.typing.Sequence[ZipOption], path: str) -> IO[Entry]:  #644 (line in Coconut source)
    """
    readEntry :: [ZipOption] -> FilePath -> IO Entry
    -- an entry for a file, a directory (without what's in it), or a link
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read_entry(opts, path))  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readEntry)  #644 (line in Coconut source)


def _with_contents(opts: _coconut.typing.Sequence[ZipOption], inside: _coconut.typing.Sequence[str], path: str) -> _coconut.typing.Iterable[str]:  #652 (line in Coconut source)
    """A path, and everything in it, with links followed unless they're kept."""  #653 (line in Coconut source)
    if (  #654 (line in Coconut source)
        not _os.path.isdir(path)  #655 (line in Coconut source)
        or OptPreserveSymbolicLinks() in opts  #656 (line in Coconut source)
        and _os.path.islink(path)):  #657 (line in Coconut source)
        return [path,]  #659 (line in Coconut source)
    real = _os.path.realpath(path)  #660 (line in Coconut source)
    if real in inside:  #661 (line in Coconut source)
        # (a link to a directory that it's in, which would never end)
        return []  #663 (line in Coconut source)
    inner = sorted(_os.listdir(path))  #664 (line in Coconut source)
    found = flatten(  #665 (line in Coconut source)
        (_with_contents(  #666 (line in Coconut source)
            opts, [*inside, real], name if path == "." else _os.path.join(path, name))  #667 (line in Coconut source)
        for name in inner))  #669 (line in Coconut source)
    return found if path == "." else _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [path,], _coconut_eager_thunk(lambda: found))))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_contents)  #652 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def _add_files(opts: _coconut.typing.Sequence[ZipOption], archive: Archive, paths: _coconut.typing.Iterable[str]) -> Archive:  #674 (line in Coconut source)
    every = (  #675 (line in Coconut source)
        flatten(map(_coconut_partial(_with_contents, opts, []), paths))  #676 (line in Coconut source)
        if OptRecursive() in opts  #677 (line in Coconut source)
        else paths)  #678 (line in Coconut source)
    entries = [_read_entry(opts, path) for path in dict.fromkeys(every)]  #680 (line in Coconut source)
    # (the first of any that end up with the same path)
    added = {entry.eRelativePath: entry for entry in reversed(entries)}  #682 (line in Coconut source)
    kept = [  #683 (line in Coconut source)
        entry  #684 (line in Coconut source)
        for entry in archive.zEntries  #685 (line in Coconut source)
        if _normalized(entry.eRelativePath) not in added]  #686 (line in Coconut source)
    firsts = [entry for entry in entries if added[entry.eRelativePath] is entry]  #688 (line in Coconut source)
    return _coconut_tail_call_of(archive._replace)(zEntries=firsts + kept)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_files)  #674 (line in Coconut source)


@_coconut_tco  #692 (line in Coconut source)
def addFilesToArchive(  #692 (line in Coconut source)
    opts: _coconut.typing.Sequence[ZipOption],  #693 (line in Coconut source)
    archive: Archive,  #694 (line in Coconut source)
    paths: _coconut.typing.Iterable[str]  #695 (line in Coconut source)
    ) -> IO[Archive]:  #696 (line in Coconut source)
    """
    addFilesToArchive :: [ZipOption] -> Archive -> [FilePath] -> IO Archive
    -- with OptRecursive, all that's in directories too. They replace entries
    --  that have the same paths
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _add_files(opts, archive, paths))  #702 (line in Coconut source)


# Writing files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addFilesToArchive)  #692 (line in Coconut source)


def _check_path(path: str) -> None:  #708 (line in Coconut source)
    """Raises UnsafePath unless a path stays in the directory that it's from."""  #709 (line in Coconut source)
    native = path.replace("/", _os.sep)  #710 (line in Coconut source)
    parts = _parts(path)  #711 (line in Coconut source)
    depths = scan(lambda depth, part: depth + (-1 if part == ".." else 1), parts, 0)  #712 (line in Coconut source)
    if (  #713 (line in Coconut source)
        path.startswith("/")  #714 (line in Coconut source)
        or _os.path.isabs(native)  #715 (line in Coconut source)
        or _os.path.splitdrive(native)[0]  #716 (line in Coconut source)
        or min(depths) < 0):  #717 (line in Coconut source)
        raise UnsafePath(path)  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_path)  #708 (line in Coconut source)


if TYPE_CHECKING:  #722 (line in Coconut source)
    @_coconut_tco  #722 (line in Coconut source)
    def _destination(opts: _coconut.typing.Sequence[ZipOption]) -> str:  #722 (line in Coconut source)
        """The directory that entries go in."""  #722 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #725 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) >= 1 and _coconut.bool():  #725 (line in Coconut source)
            _coconut_case_item_2 = opts[0]  # pyright: ignore[reportGeneralTypeIssues]  #725 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, OptDestination)  #725 (line in Coconut source)
            path = _coconut_case_item_2.path  #725 (line in Coconut source)
            return path  #725 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #726 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) >= 1:  #726 (line in Coconut source)
            rest = _coconut.list(opts)[1:]  #726 (line in Coconut source)
            return _destination(rest)  #726 (line in Coconut source)
        return ""  #727 (line in Coconut source)


else:  #722 (line in Coconut source)
    @_coconut_tco  #722 (line in Coconut source)
    @_coconut_match_params('1 opts', {"opts": '_coconut.typing.Sequence[ZipOption]', "return": 'str'})  #722 (line in Coconut source)
    def _destination(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #722 (line in Coconut source)
        """The directory that entries go in."""  #722 (line in Coconut source)
        while True:  #722 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #722 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #722 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #722 (line in Coconut source)
            if not _coconut_match_check_4:  #725 (line in Coconut source)
                if not TYPE_CHECKING:  #725 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #725 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #725 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #725 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[0]  #725 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) >= 1):  #725 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #725 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, OptDestination):  #725 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is OptDestination and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, OptDestination, 'OptDestination', 1)  #725 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #725 (line in Coconut source)
                                    _coconut_match_set_name_path = _coconut_match_temp_25[0]  #725 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #725 (line in Coconut source)
                                        _coconut_match_check_4 = True  #725 (line in Coconut source)
                    if _coconut_match_check_4:  #725 (line in Coconut source)
                        path = _coconut_match_set_name_path  #725 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #725 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([OptDestination(path)] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #725 (line in Coconut source)

                        return path  #725 (line in Coconut source)

            if not _coconut_match_check_4:  #726 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #726 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #726 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #726 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) >= 1):  #726 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.list(_coconut_match_temp_26)[1:]  #726 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_27  #726 (line in Coconut source)
                            if not _coconut_match_kwargs:  #726 (line in Coconut source)
                                _coconut_match_check_4 = True  #726 (line in Coconut source)
                    if _coconut_match_check_4:  #726 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #726 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #726 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #726 (line in Coconut source)

                        try:  #726 (line in Coconut source)
                            _coconut_tre_check_0 = _destination is _coconut_recursive_func_2  #726 (line in Coconut source)
                        except _coconut.NameError:  #726 (line in Coconut source)
                            _coconut_tre_check_0 = False  #726 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #726 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (rest,), {}  #726 (line in Coconut source)
                            continue  #726 (line in Coconut source)
                        else:  #726 (line in Coconut source)
                            return _coconut_tail_call_of(_destination)(rest)  #726 (line in Coconut source)


            if not _coconut_match_check_4:  #727 (line in Coconut source)
                if _coconut_match_args_len == 1:  #727 (line in Coconut source)
                    if not _coconut_match_kwargs:  #727 (line in Coconut source)
                        _coconut_match_check_4 = True  #727 (line in Coconut source)
                if _coconut_match_check_4:  #727 (line in Coconut source)

                    return ""  #727 (line in Coconut source)



            if _coconut_match_check_4 is False:  #722 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _destination', _coconut_match_args, _coconut_match_kwargs)  #722 (line in Coconut source)
            return None  #722 (line in Coconut source)

    _coconut_recursive_func_2 = _destination  #722 (line in Coconut source)



def _replace_file(path: str, contents: bytes) -> None:  #730 (line in Coconut source)
    """Writes a whole file, or if something goes wrong, leaves the old one."""  #731 (line in Coconut source)
    temporary = f"{path}.{_secrets.token_hex(4)}.tmp"  #732 (line in Coconut source)
    try:  #733 (line in Coconut source)
        with open(temporary, "xb") as file:  #734 (line in Coconut source)
            file.write(contents)  #735 (line in Coconut source)
        _os.replace(temporary, path)  #736 (line in Coconut source)
    except BaseException:  #737 (line in Coconut source)
        if _os.path.exists(temporary):  #738 (line in Coconut source)
            _os.remove(temporary)  #739 (line in Coconut source)
        raise  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replace_file)  #730 (line in Coconut source)


def _write_contents(opts: _coconut.typing.Sequence[ZipOption], entry: Entry, path: str) -> None:  #743 (line in Coconut source)
    kind = "extracting" if entry.eCompressionMethod == NoCompression() else " inflating"  #744 (line in Coconut source)
    _said(opts, f"{kind}: {path}")  #745 (line in Coconut source)
    contents = fromEntry(entry)  #746 (line in Coconut source)
    if _zlib.crc32(contents) != entry.eCRC32:  #747 (line in Coconut source)
        raise CRC32Mismatch(path)  #748 (line in Coconut source)
    _replace_file(path, contents)  #749 (line in Coconut source)
    mode = entryCMode(entry) & 0o777  #750 (line in Coconut source)
    if entry.eVersionMadeBy >> 8 == 3 and mode:  #751 (line in Coconut source)
        _os.chmod(path, mode)  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_contents)  #743 (line in Coconut source)


def _write_entry(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> Unit:  #755 (line in Coconut source)
    if isEncryptedEntry(entry):  #756 (line in Coconut source)
        raise CannotWriteEncryptedEntry(entry.eRelativePath)  #757 (line in Coconut source)
    _check_path(entry.eRelativePath)  #758 (line in Coconut source)
    path = _os.path.join(_destination(opts), entry.eRelativePath)  #759 (line in Coconut source)
    directory = _os.path.dirname(path)  #760 (line in Coconut source)
    if directory and not _os.path.isdir(directory):  #761 (line in Coconut source)
        _said(opts, f"  creating: {directory}")  #762 (line in Coconut source)
        _os.makedirs(directory, exist_ok=True)  #763 (line in Coconut source)
    if not path.endswith("/"):  #764 (line in Coconut source)
        _write_contents(opts, entry, path)  #765 (line in Coconut source)
    time = entry.eLastModified - _zone(entry.eLastModified)  #766 (line in Coconut source)
    _os.utime(path, (time, time))  #767 (line in Coconut source)
    return ()  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_entry)  #755 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def writeEntry(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> IO[Unit]:  #771 (line in Coconut source)
    """
    writeEntry :: [ZipOption] -> Entry -> IO ()
    -- writes the entry's file, in the destination if there is one, with its
    --  time and permissions
    """  #776 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_entry(opts, entry))  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeEntry)  #771 (line in Coconut source)


def _check_above(top: str, path: str) -> None:  #780 (line in Coconut source)
    """Raises UnsafePath if any directory that path is in is a link."""  #781 (line in Coconut source)
    above = _coconut_iter_getitem(scan(_os.path.join, _parts(path)[:-1], top), _coconut.slice(1, None))  #782 (line in Coconut source)
    if any(map(_os.path.islink, above)):  #783 (line in Coconut source)
        raise UnsafePath(path)  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_above)  #780 (line in Coconut source)


def _make_link(target: str, path: str) -> None:  #787 (line in Coconut source)
    try:  #788 (line in Coconut source)
        _os.symlink(target, path)  #789 (line in Coconut source)
    except FileExistsError:  #790 (line in Coconut source)
        _os.remove(path)  #791 (line in Coconut source)
        _os.symlink(target, path)  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_link)  #787 (line in Coconut source)


@_coconut_tco  #795 (line in Coconut source)
def _write_link(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> Unit:  #795 (line in Coconut source)
    if OptPreserveSymbolicLinks() not in opts or not isEntrySymbolicLink(entry):  #796 (line in Coconut source)
        return _coconut_tail_call_of(_write_entry)(opts, entry)  #797 (line in Coconut source)
    _check_path(entry.eRelativePath)  #798 (line in Coconut source)
    top = _destination(opts)  #799 (line in Coconut source)
    _check_above(top, entry.eRelativePath)  #800 (line in Coconut source)
    path = _os.path.join(top, entry.eRelativePath)  #801 (line in Coconut source)
    target = fromEntry(entry).decode("utf-8", "surrogateescape")  #802 (line in Coconut source)
    _said(opts, f"linking {path} to {target}")  #803 (line in Coconut source)
    _os.makedirs(_os.path.dirname(path) or ".", exist_ok=True)  #804 (line in Coconut source)
    _make_link(target, path)  #805 (line in Coconut source)
    return ()  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_link)  #795 (line in Coconut source)


@_coconut_tco  #809 (line in Coconut source)
def writeSymbolicLinkEntry(opts: _coconut.typing.Sequence[ZipOption], entry: Entry) -> IO[Unit]:  #809 (line in Coconut source)
    """
    writeSymbolicLinkEntry :: [ZipOption] -> Entry -> IO ()
    -- makes the link that an entry is, with OptPreserveSymbolicLinks. (What
    --  it's to isn't checked, so don't use it for archives from strangers)
    """  #814 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_link(opts, entry))  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeSymbolicLinkEntry)  #809 (line in Coconut source)


def _extract(opts: _coconut.typing.Sequence[ZipOption], archive: Archive) -> Unit:  #818 (line in Coconut source)
    links, others = (lift((_coconut_comma_op))(_coconut_builtin_partial(  #819 (line in Coconut source)
        filter, isEntrySymbolicLink),  #820 (line in Coconut source)
        _coconut_builtin_partial(filter, _coconut_forward_compose(isEntrySymbolicLink, (_coconut.operator.not_)))))(  #821 (line in Coconut source)
        archive.zEntries)  #819 (line in Coconut source)
    # (links are last, so that nothing is written through them)
    consume(map(_coconut_partial(_write_entry, opts), others))  #824 (line in Coconut source)
    consume(map(_coconut_partial(_write_link, opts), links))  #825 (line in Coconut source)
    return ()  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extract)  #818 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def extractFilesFromArchive(opts: _coconut.typing.Sequence[ZipOption], archive: Archive) -> IO[Unit]:  #829 (line in Coconut source)
    """
    extractFilesFromArchive :: [ZipOption] -> Archive -> IO ()
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _extract(opts, archive))  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractFilesFromArchive)  #829 (line in Coconut source)


__all__ = [  #836 (line in Coconut source)
    "CompressionMethod",  #837 (line in Coconut source)
    "EncryptionMethod",  #838 (line in Coconut source)
    "Entry",  #839 (line in Coconut source)
    "Archive",  #840 (line in Coconut source)
    "ZipOption",  #841 (line in Coconut source)
    "ZipException",  #842 (line in Coconut source)
    "CRC32Mismatch",  #843 (line in Coconut source)
    "UnsafePath",  #844 (line in Coconut source)
    "CannotWriteEncryptedEntry",  #845 (line in Coconut source)
    "Zip64NotSupported",  #846 (line in Coconut source)
    "emptyArchive",  #847 (line in Coconut source)
    "filesInArchive",  #848 (line in Coconut source)
    "deleteEntryFromArchive",  #849 (line in Coconut source)
    "addEntryToArchive",  #850 (line in Coconut source)
    "findEntryByPath",  #851 (line in Coconut source)
    "fromEntry",  #852 (line in Coconut source)
    "isEncryptedEntry",  #853 (line in Coconut source)
    "toEntry",  #854 (line in Coconut source)
    "fromEncryptedEntry",  #855 (line in Coconut source)
    "fromArchive",  #856 (line in Coconut source)
    "toArchiveOrFail",  #857 (line in Coconut source)
    "toArchive",  #858 (line in Coconut source)
    "entryCMode",  #859 (line in Coconut source)
    "isEntrySymbolicLink",  #860 (line in Coconut source)
    "symbolicLinkEntryTarget",  #861 (line in Coconut source)
    "readEntry",  #862 (line in Coconut source)
    "addFilesToArchive",  #863 (line in Coconut source)
    "writeEntry",  #864 (line in Coconut source)
    "writeSymbolicLinkEntry",  #865 (line in Coconut source)
    "extractFilesFromArchive",  #866 (line in Coconut source)
    "Deflate",  #867 (line in Coconut source)
    "NoCompression",  #868 (line in Coconut source)
    "NoEncryption",  #869 (line in Coconut source)
    "PKWAREEncryption",  #870 (line in Coconut source)
    "OptRecursive",  #871 (line in Coconut source)
    "OptVerbose",  #872 (line in Coconut source)
    "OptDestination",  #873 (line in Coconut source)
    "OptLocation",  #874 (line in Coconut source)
    "OptPreserveSymbolicLinks"]  #875 (line in Coconut source)
