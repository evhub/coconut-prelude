#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x474702f0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Index.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Index: finding one file in an archive, without reading
everything before it. An index is made once, from the archive's entries,
and can be kept in a file of its own, in the format that Haskell's has.

    match build(Tar.read(archive)):
        case Right(index):
            match lookup(index, "dir/file.txt"):
                case Just(TarFileEntry(offset)):
                    entry = await hReadEntry(handle, offset)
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



import struct as _struct  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude import _coconut_op_U3c_U26_U3e  #16 (line in Coconut source)
from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.classes import seqM  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import Unit  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Nothing  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import read  #21 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Done  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entries  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Fail  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import EntryContent  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Next  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import OtherEntryType  #22 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import foldlEntries  #22 (line in Coconut source)
from prelude.Control.Exception import throwIO  #33 (line in Coconut source)
from prelude.Data.ByteString import hGet  #34 (line in Coconut source)
from prelude.System.IO import AbsoluteSeek  #35 (line in Coconut source)
from prelude.System.IO import hFileSize  #35 (line in Coconut source)
from prelude.System.IO import hSeek  #35 (line in Coconut source)

#: type TarEntryOffset = Word32 -- in blocks of 512 bytes
TarEntryOffset = int  #38 (line in Coconut source)


# Indexes:


class TarIndex(_coconut.NamedTuple("TarIndex", [("names", 'T.Any'), ("end", 'int')])):  #44 (line in Coconut source)
    """
    data TarIndex
    -- the offset of each file, or another mapping if it's a directory, and
    --  where the archive's entries end
    """  #49 (line in Coconut source)


    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('names', 'end')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        names: T.Any  #44 (line in Coconut source)
        end: int  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names, end,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names', 'end'))  #44 (line in Coconut source)

class _coconut_union_TarIndexEntry(_coconut.union_base):  #52 (line in Coconut source)
    """
    data TarIndexEntry = TarFileEntry TarEntryOffset | TarDir [(FilePath, TarIndexEntry)]
    -- TarDir only has a directory that something is in: the offset of an
    --  empty one, as of a file, is in a TarFileEntry
    """  #57 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TarFileEntry], _coconut.typing.Type[TarDir]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TarIndexEntry]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('TarFileEntry', 'TarDir')  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TarIndexEntry = _coconut.class_named(_coconut_py_str('TarIndexEntry'))(_coconut_union_TarIndexEntry)  #52 (line in Coconut source)
class TarFileEntry(_coconut_union_TarIndexEntry, _coconut.NamedTuple("TarFileEntry", [("offset", 'int')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('offset',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        offset: int  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (offset,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('offset',))  #58 (line in Coconut source)
class TarDir(_coconut_union_TarIndexEntry, _coconut.NamedTuple("TarDir", [("contents", 'T.List[(_coconut.typing.Tuple[str, TarIndexEntry])]')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('contents',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        contents: T.List[(_coconut.typing.Tuple[str, TarIndexEntry])]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #59 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    TarIndexEntry: _coconut.typing.TypeAlias = TarFileEntry | TarDir  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_TarIndexEntry.__union_variants__ = (TarFileEntry, TarDir)  #52 (line in Coconut source)
    _coconut_union_TarIndexEntry.__union__ = _coconut_union_TarIndexEntry  #52 (line in Coconut source)
    TarIndexEntry = _coconut_union_TarIndexEntry  #52 (line in Coconut source)

def _parts(path: bytes) -> _coconut.typing.Sequence[bytes]:  #62 (line in Coconut source)
    """splitDirectories, for a path in an archive."""  #63 (line in Coconut source)
    parts = [part for part in path.split(b"/") if part]  #64 (line in Coconut source)
    return [b"/", *parts] if path.startswith(b"/") else parts  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #62 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _decoded(name: bytes) -> str:  #68 (line in Coconut source)
    return _coconut_tail_call_of(name.decode)("utf-8", "surrogateescape")  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #68 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    def _index_entry(found: T.Any) -> TarIndexEntry:  #71 (line in Coconut source)

        if _coconut.isinstance(found, int):  #73 (line in Coconut source)
            offset = found  #73 (line in Coconut source)
            return TarFileEntry(offset)  #73 (line in Coconut source)
        names = found  #74 (line in Coconut source)
        return TarDir(  #74 (line in Coconut source)
            [(_decoded(name), _index_entry(found)) for name, found in names.items()])  #75 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'T.Any', "return": 'TarIndexEntry'})  #71 (line in Coconut source)
    def _index_entry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("offset" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("offset")  #73 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, int):  #73 (line in Coconut source)
                    _coconut_match_set_name_offset = _coconut_match_temp_0  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #73 (line in Coconut source)

                return TarFileEntry(offset)  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #74 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_1  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                names = _coconut_match_set_name_names  #74 (line in Coconut source)

                return TarDir(  #74 (line in Coconut source)
                    [(_decoded(name), _index_entry(found)) for name, found in names.items()])  #75 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _index_entry', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




@_coconut_tco  #79 (line in Coconut source)
def lookup(index: TarIndex, path: str) -> Maybe[TarIndexEntry]:  #79 (line in Coconut source)
    """
    lookup :: TarIndex -> FilePath -> Maybe TarIndexEntry
    """  #82 (line in Coconut source)
    _coconut_where_parts_0 = [  #84 (line in Coconut source)
        part  #85 (line in Coconut source)
        for part in _parts(path.encode("utf-8", "surrogateescape"))  #86 (line in Coconut source)
        if part != b"."]  #87 (line in Coconut source)
    _coconut_where_found_0 = reduce(_inside, _coconut_where_parts_0, index.names)  #89 (line in Coconut source)


    if _coconut_where_found_0 is None:  #83 (line in Coconut source)
        return nothing  #83 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_index_entry(_coconut_where_found_0))  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #79 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _inside(names: T.Any, part: bytes) -> T.Any:  #92 (line in Coconut source)
    if names is None or (_coconut.isinstance)(names, int):  #93 (line in Coconut source)
        return None  #93 (line in Coconut source)
    return _coconut_tail_call_of(names.get)(part)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #92 (line in Coconut source)


def _offsets(before: _coconut.typing.Sequence[bytes], names: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[str, int])]:  #96 (line in Coconut source)
    if (_coconut.isinstance)(names, int):  #97 (line in Coconut source)
        path = b"/".join(before)  #98 (line in Coconut source)
        return [(_decoded(path[1:] if path.startswith(b"//") else path), names),]  #99 (line in Coconut source)
    return flatten((_offsets([*before, name], found) for name, found in names.items()))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offsets)  #96 (line in Coconut source)


def toList(index: TarIndex) -> T.List[(_coconut.typing.Tuple[str, int])]:  #103 (line in Coconut source)
    """
    toList :: TarIndex -> [(FilePath, TarEntryOffset)]
    """  #106 (line in Coconut source)
    return list(_offsets([], index.names))  #107 (line in Coconut source)


# Building one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #103 (line in Coconut source)


class IndexBuilder(_coconut.NamedTuple("IndexBuilder", [("added", 'T.Any'), ("end", 'int')])):  #113 (line in Coconut source)
    """
    data IndexBuilder
    -- an index that entries can be added to, and where the next one is
    """  #117 (line in Coconut source)

    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('added', 'end')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        added: T.Any  #113 (line in Coconut source)
        end: int  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (added, end,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #119 (line in Coconut source)
        return (_coconut.isinstance)(other, IndexBuilder) and finalise(self) == finalise(  #120 (line in Coconut source)
            T.cast(T.Any, other))  #121 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #124 (line in Coconut source)
        return not self == other  #124 (line in Coconut source)


    def __hash__(self) -> int:  #126 (line in Coconut source)
        return hash(self.end)  #126 (line in Coconut source)


    def __repr__(self) -> str:  #128 (line in Coconut source)
        return f"unfinalise({finalise(self)!r})"  #128 (line in Coconut source)


    #: empty :: IndexBuilder

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('added', 'end'))  #128 (line in Coconut source)

empty = IndexBuilder(None, 0)  #132 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    def _blocks(content: EntryContent) -> int:  #135 (line in Coconut source)
        """How many blocks an entry's content takes."""  #135 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut.isinstance(content, NormalFile):  #138 (line in Coconut source)
            _coconut_case_size_0 = _coconut.data_fields_tuple(_coconut.fields_of(NormalFile)(content))[1]  #138 (line in Coconut source)
            return -(-_coconut_case_size_0 // 512)  #138 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType):  #139 (line in Coconut source)
            _coconut_case_size_1 = _coconut.data_fields_tuple(_coconut.fields_of(OtherEntryType)(content))[2]  #139 (line in Coconut source)
            return -(-_coconut_case_size_1 // 512)  #139 (line in Coconut source)
        return 0  #140 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'EntryContent', "return": 'int'})  #135 (line in Coconut source)
    def _blocks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """How many blocks an entry's content takes."""  #135 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_1:  #138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, NormalFile if TYPE_CHECKING or _coconut_type(NormalFile) is _coconut_type else _coconut_checkable(NormalFile)):  #138 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_3[1]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_1 = True  #138 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #138 (line in Coconut source)
                        _coconut_match_check_1 = None  #138 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, NormalFile, 'NormalFile', 2, ())  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                size = _coconut_match_set_name_size  #138 (line in Coconut source)

                return -(-size // 512)  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, OtherEntryType if TYPE_CHECKING or _coconut_type(OtherEntryType) is _coconut_type else _coconut_checkable(OtherEntryType)):  #139 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_5[2]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_1 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #139 (line in Coconut source)
                        _coconut_match_check_1 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, OtherEntryType, 'OtherEntryType', 3, ())  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                size = _coconut_match_set_name_size  #139 (line in Coconut source)

                return -(-size // 512)  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)

                return 0  #140 (line in Coconut source)



        if not _coconut_match_check_1:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _blocks', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #135 (line in Coconut source)




def nextEntryOffset(entry: Entry, offset: int) -> int:  #143 (line in Coconut source)
    """
    nextEntryOffset :: Entry -> TarEntryOffset -> TarEntryOffset
    -- where the entry after one is, if the one is at offset
    """  #147 (line in Coconut source)
    return offset + 1 + _blocks(entry.entryContent)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextEntryOffset)  #143 (line in Coconut source)


def addNextEntry(entry: Entry, builder: IndexBuilder) -> IndexBuilder:  #151 (line in Coconut source)
    """
    addNextEntry :: Entry -> IndexBuilder -> IndexBuilder
    -- every one of an archive's entries has to be added or skipped, in order
    """  #155 (line in Coconut source)
    _coconut_where_path_0 = [*_parts(entry.entryTarPath.prefix), *_parts(entry.entryTarPath.name)]  #159 (line in Coconut source)


    return IndexBuilder(  #156 (line in Coconut source)
        ((_coconut_where_path_0, builder.end), builder.added), nextEntryOffset(entry, builder.end))  #157 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addNextEntry)  #151 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def skipNextEntry(entry: Entry, builder: IndexBuilder) -> IndexBuilder:  #162 (line in Coconut source)
    """
    skipNextEntry :: Entry -> IndexBuilder -> IndexBuilder
    -- goes past an entry, leaving it out of the index
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(builder._replace)(end=nextEntryOffset(entry, builder.end))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipNextEntry)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _named(added: _coconut.typing.Iterable[T.Any]) -> T.Any:  #170 (line in Coconut source)
    """What paths with the same start have, where a later one replaces what it is."""  #171 (line in Coconut source)
    items = list(added)  #172 (line in Coconut source)
    own = max((i for i, (path, _) in enumerate(items) if not path), default=-1)  #173 (line in Coconut source)
    if own == len(items) - 1:  #174 (line in Coconut source)
        return items[own][1]  #175 (line in Coconut source)
    return _coconut_tail_call_of(_tree)(items[own + 1:])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #170 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _tree(added: _coconut.typing.Iterable[T.Any]) -> T.Any:  #179 (line in Coconut source)
    """Each name that paths start with, in the order that they were added in."""  #180 (line in Coconut source)
    named = collectby(lambda item: item[0][0], added, lambda item: (item[0][1:], item[1]))  #181 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({name: _named(items) for name, items in named.items()})  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree)  #179 (line in Coconut source)


def finalise(builder: IndexBuilder) -> TarIndex:  #185 (line in Coconut source)
    """
    finalise :: IndexBuilder -> TarIndex
    """  #188 (line in Coconut source)
    _coconut_where_added_0 = list(unfold(lambda rest: rest, builder.added))  #190 (line in Coconut source)


    return TarIndex(_tree([item for item in reversed(_coconut_where_added_0) if item[0]]), builder.end)  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalise)  #185 (line in Coconut source)


def unfinalise(index: TarIndex) -> IndexBuilder:  #193 (line in Coconut source)
    """
    unfinalise :: TarIndex -> IndexBuilder
    -- to add the entries of an archive that has been appended to
    """  #197 (line in Coconut source)
    _coconut_where_items_0 = (  #201 (line in Coconut source)
        (_parts(path.encode("utf-8", "surrogateescape")), offset)  #202 (line in Coconut source)
        for path, offset in toList(index))  #203 (line in Coconut source)


    return IndexBuilder(  #198 (line in Coconut source)
        reduce(lambda rest, item: (item, rest), _coconut_where_items_0, T.cast(T.Any, None)), index.end)  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfinalise)  #193 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def build(entries: Entries[_coconut_typevar_E_0]) -> Either[_coconut_typevar_E_0, TarIndex]:  #207 (line in Coconut source)
    """
    build :: Entries e -> Either e TarIndex
    """  #210 (line in Coconut source)
    _coconut_case_match_to_0 = foldlEntries(lambda builder, entry: addNextEntry(entry, builder), empty, entries)  #211 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #212 (line in Coconut source)
    if TYPE_CHECKING:  #212 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #212 (line in Coconut source)
        _coconut_match_set_name_error = _coconut.unmatched  #212 (line in Coconut source)
        error = _coconut.unmatched  #212 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #212 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #212 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #212 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #212 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_7[0]  #212 (line in Coconut source)
                _coconut_case_match_check_0 = True  #212 (line in Coconut source)
    if _coconut_case_match_check_0:  #212 (line in Coconut source)
        error = _coconut_match_set_name_error  #212 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #212 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Left((error, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #212 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #212 (line in Coconut source)
        return _coconut_tail_call_of(Left)(error)  #212 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #213 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #213 (line in Coconut source)
            _coconut_match_set_name_builder = _coconut.unmatched  #213 (line in Coconut source)
            builder = _coconut.unmatched  #213 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #213 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #213 (line in Coconut source)
                _coconut_match_set_name_builder = _coconut_match_temp_8[0]  #213 (line in Coconut source)
                _coconut_case_match_check_0 = True  #213 (line in Coconut source)
        if _coconut_case_match_check_0:  #213 (line in Coconut source)
            builder = _coconut_match_set_name_builder  #213 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #213 (line in Coconut source)
            return _coconut_tail_call_of(Right)(finalise(builder))  #213 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #211 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #211 (line in Coconut source)
                _coconut.match_already_handled()  #211 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #211 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #211 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_match_to_0))[0]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #211 (line in Coconut source)
                    _coconut.match_already_handled()  #211 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #211 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #211 (line in Coconut source)
            else:  #211 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #211 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #211 (line in Coconut source)

    raise _coconut_MatchError('match foldlEntries((builder, entry) => addNextEntry(entry, builder), empty, entries):', _coconut_case_match_to_0)  #211 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(build)  #207 (line in Coconut source)


def indexNextEntryOffset(builder: IndexBuilder) -> int:  #216 (line in Coconut source)
    """
    indexNextEntryOffset :: IndexBuilder -> TarEntryOffset
    """  #219 (line in Coconut source)
    return builder.end  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexNextEntryOffset)  #216 (line in Coconut source)


def indexEndEntryOffset(index: TarIndex) -> int:  #223 (line in Coconut source)
    """
    indexEndEntryOffset :: TarIndex -> TarEntryOffset
    -- where the archive's entries end, and more can be written
    """  #227 (line in Coconut source)
    return index.end  #228 (line in Coconut source)


# Keeping one:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexEndEntryOffset)  #223 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _words(ns: _coconut.typing.Iterable[int]) -> bytes:  #234 (line in Coconut source)
    numbers = list(ns)  #235 (line in Coconut source)
    return _coconut_tail_call_of(_struct.pack)(f">{len(numbers)}I", *numbers)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #234 (line in Coconut source)


def _all_names(names: T.Any) -> _coconut.typing.Iterable[bytes]:  #239 (line in Coconut source)
    return (() if (_coconut.isinstance)(names, int)  #241 (line in Coconut source)
        else flatten((_coconut_chain(_coconut.next(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [name,], lambda: _all_names(found))) for found, name in ((found, name),))) for name, found in names.items())))  #242 (line in Coconut source)


#: the bit that a directory's name has, in the numbers of the trie
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_names)  #239 (line in Coconut source)


_DIRECTORY = 1 << 31  #247 (line in Coconut source)


def _layers(ids: T.Dict[bytes, int], directories: _coconut.typing.Iterable[T.Any], offset: int) -> _coconut.typing.Iterable[int]:  #250 (line in Coconut source)
    """
    The numbers for directories that are equally deep, and then for the ones in
    them, which start at offset. A directory has how many names it has, their ids
    in order, and for each a file's offset, or where its directory is.
    """  #255 (line in Coconut source)
    rows = [  #256 (line in Coconut source)
        sorted((  #257 (line in Coconut source)
                (ids[name] | (0 if (_coconut.isinstance)(found, int) else _DIRECTORY), found)  #259 (line in Coconut source)
                for name, found in names.items()),  #260 (line in Coconut source)
            key=_coconut.operator.itemgetter((0)))  #262 (line in Coconut source)
        for names in directories]  #264 (line in Coconut source)
    inner = [found for row in rows for _, found in row if not (_coconut.isinstance)(found, int)]  #266 (line in Coconut source)
    if not rows:  #267 (line in Coconut source)
        return ()  #268 (line in Coconut source)
    places = list(scan((_coconut.operator.add), (2 * len(names) + 1 for names in inner), offset))  #269 (line in Coconut source)
    where_is = iter(places)  #270 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: flatten(([  #271 (line in Coconut source)
            len(row),  #273 (line in Coconut source)
            *(key for key, _ in row),  #274 (line in Coconut source)
            *(x if (_coconut.isinstance)(x, int) else next(where_is) for _, x in row)]  #275 (line in Coconut source)
        for row in rows)),  #277 (line in Coconut source)
        lambda: _layers(ids, inner, places[-1]))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layers)  #250 (line in Coconut source)


def serialise(index: TarIndex) -> bytes:  #281 (line in Coconut source)
    """
    serialise :: TarIndex -> ByteString
    """  #284 (line in Coconut source)
    ids = {name: i for i, name in enumerate(dict.fromkeys(_all_names(index.names)))}  #285 (line in Coconut source)
    names = sorted(ids)  #286 (line in Coconut source)
    places = {name: i for i, name in enumerate(names)}  #287 (line in Coconut source)
    joined = b"".join(names)  #288 (line in Coconut source)
    trie = list(_layers(ids, [index.names,], 2 * len(index.names) + 1))  #289 (line in Coconut source)
    return b"".join([  #290 (line in Coconut source)
        _words([2, index.end, len(joined), len(names) + 1]),  #291 (line in Coconut source)
        joined,  #292 (line in Coconut source)
        _words(scan((_coconut.operator.add), map(len, names), 0)),  #293 (line in Coconut source)
        _words((ids[name] for name in names)),  #294 (line in Coconut source)
        _words((places[name] for name in ids)),  #295 (line in Coconut source)
        _words([len(trie), *trie])])  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serialise)  #281 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _directory_at(names: _coconut.typing.Sequence[bytes], trie: _coconut.typing.Sequence[int], place: int) -> T.Any:  #300 (line in Coconut source)
    size = trie[place]  #301 (line in Coconut source)
    keys = trie[place + 1:place + 1 + size]  #302 (line in Coconut source)
    values = trie[place + 1 + size:place + 1 + 2 * size]  #303 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #304 (line in Coconut source)
        names[key & ~_DIRECTORY]: _directory_at(  #305 (line in Coconut source)
            names, trie, x  #306 (line in Coconut source)
        ) if key & _DIRECTORY else x  #307 (line in Coconut source)
        for key, x in zip(keys, values)})  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory_at)  #300 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _read_words(contents: bytes, start: int, size: int) -> _coconut.typing.Sequence[int]:  #312 (line in Coconut source)
    return _coconut_tail_call_of(_struct.unpack_from)(f">{size}I", contents, start)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_words)  #312 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _deserialised(contents: bytes) -> Maybe[(_coconut.typing.Tuple[TarIndex, bytes])]:  #316 (line in Coconut source)
    version, end, length, count_ = _read_words(contents, 0, 4)  #317 (line in Coconut source)
    if version not in (1, 2):  #318 (line in Coconut source)
        return nothing  #319 (line in Coconut source)
    joined = contents[16:16 + length]  #320 (line in Coconut source)
    ends = _read_words(contents, 16 + length, count_)  #321 (line in Coconut source)
    ids_at = 16 + length + 4 * count_  #322 (line in Coconut source)
    # (the first version had no ids: they were the places in order)
    tables = 0 if version == 1 else 8 * (count_ - 1)  #324 (line in Coconut source)
    places = (  #325 (line in Coconut source)
        range(count_ - 1)  #326 (line in Coconut source)
        if version == 1  #327 (line in Coconut source)
        else _read_words(contents, ids_at + tables // 2, count_ - 1))  #328 (line in Coconut source)
    names = [joined[ends[place]:ends[place + 1]] for place in places]  #330 (line in Coconut source)
    trie_at = ids_at + tables  #331 (line in Coconut source)
    size, = _read_words(contents, trie_at, 1)  #332 (line in Coconut source)
    trie = _read_words(contents, trie_at + 4, size)  #333 (line in Coconut source)
    return _coconut_tail_call_of(Just)((  #334 (line in Coconut source)
            TarIndex(_directory_at(names, trie, 0), end),  #336 (line in Coconut source)
            contents[trie_at + 4 + 4 * size:]))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deserialised)  #316 (line in Coconut source)


def deserialise(contents: bytes) -> Maybe[(_coconut.typing.Tuple[TarIndex, bytes])]:  #342 (line in Coconut source)
    """
    deserialise :: ByteString -> Maybe (TarIndex, ByteString)
    -- an index, and what's after it
    """  #346 (line in Coconut source)
    try:  #347 (line in Coconut source)
        return _deserialised(contents)  #348 (line in Coconut source)
    except (_struct.error, IndexError):  #349 (line in Coconut source)
        return nothing  #350 (line in Coconut source)


# Reading entries from a file:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deserialise)  #342 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def hSeekEntryOffset(handle: T.Any, offset: int) -> IO[Unit]:  #356 (line in Coconut source)
    """
    hSeekEntryOffset :: Handle -> TarEntryOffset -> IO ()
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(hSeek)(handle, AbsoluteSeek(), offset * 512)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSeekEntryOffset)  #356 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def hSeekEntryContentOffset(handle: T.Any, offset: int) -> IO[Unit]:  #363 (line in Coconut source)
    """
    hSeekEntryContentOffset :: Handle -> TarEntryOffset -> IO ()
    -- goes to what's in the entry at offset
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(hSeekEntryOffset)(handle, offset + 1)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSeekEntryContentOffset)  #363 (line in Coconut source)


@do  #371 (line in Coconut source)
@_coconut_lazy_annotated  #372 (line in Coconut source)
async def hReadEntryHeaderOrEof(handle: T.Any, offset: int) -> IO[Maybe[(_coconut.typing.Tuple[Entry, int])]]:  #372 (line in Coconut source)
    """
    hReadEntryHeaderOrEof :: Handle -> TarEntryOffset -> IO (Maybe (Entry, TarEntryOffset))
    -- an entry without its content, and where the next one is; or Nothing at
    --  the end
    """  #377 (line in Coconut source)
    await hSeekEntryOffset(handle, offset)  #378 (line in Coconut source)
    _coconut_case_match_to_1 = read(await hGet(handle, 1024))  #379 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #380 (line in Coconut source)
    if TYPE_CHECKING:  #380 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #380 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #380 (line in Coconut source)
        entry = _coconut.unmatched  #380 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Next if TYPE_CHECKING or _coconut_type(Next) is _coconut_type else _coconut_checkable(Next)):  #380 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Next, 'Next', 2)  # type: _coconut_matched_fields  #380 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #380 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_9[0]  #380 (line in Coconut source)
            _coconut_case_match_check_1 = True  #380 (line in Coconut source)
    if _coconut_case_match_check_1:  #380 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #380 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #380 (line in Coconut source)
        return pure(Just((entry, nextEntryOffset(entry, offset))))  #381 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #382 (line in Coconut source)
        if TYPE_CHECKING:  #382 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #382 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #382 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Done, 'Done', 0)  # type: _coconut_matched_fields  #382 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #382 (line in Coconut source)
                _coconut_case_match_check_1 = True  #382 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #382 (line in Coconut source)
            return pure(nothing)  #383 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #384 (line in Coconut source)
        if TYPE_CHECKING:  #384 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #384 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #384 (line in Coconut source)
            error = _coconut.unmatched  #384 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #384 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #384 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_11[0]  #384 (line in Coconut source)
                _coconut_case_match_check_1 = True  #384 (line in Coconut source)
        if _coconut_case_match_check_1:  #384 (line in Coconut source)
            error = _coconut_match_set_name_error  #384 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #384 (line in Coconut source)
            return throwIO(error)  #385 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #379 (line in Coconut source)
        if TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #379 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Done, 0)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Fail, 1)[0] or Fail):  #379 (line in Coconut source)
                _coconut.match_already_handled()  #379 (line in Coconut source)
            else:  #379 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #379 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #379 (line in Coconut source)


@do  #388 (line in Coconut source)
@_coconut_lazy_annotated  #389 (line in Coconut source)
async def hReadEntryHeader(handle: T.Any, offset: int) -> IO[Entry]:  #389 (line in Coconut source)
    """
    hReadEntryHeader :: Handle -> TarEntryOffset -> IO Entry
    -- an entry without its content (but with its size)
    """  #393 (line in Coconut source)
    await hSeekEntryOffset(handle, offset)  #394 (line in Coconut source)
    _coconut_case_match_to_2 = read(await hGet(handle, 512))  #395 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #396 (line in Coconut source)
    if TYPE_CHECKING:  #396 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #396 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #396 (line in Coconut source)
        entry = _coconut.unmatched  #396 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Next if TYPE_CHECKING or _coconut_type(Next) is _coconut_type else _coconut_checkable(Next)):  #396 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Next, 'Next', 2)  # type: _coconut_matched_fields  #396 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #396 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_12[0]  #396 (line in Coconut source)
            _coconut_case_match_check_2 = True  #396 (line in Coconut source)
    if _coconut_case_match_check_2:  #396 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #396 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #396 (line in Coconut source)
        return pure(entry)  #397 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #398 (line in Coconut source)
            _coconut_match_set_name_error = _coconut.unmatched  #398 (line in Coconut source)
            error = _coconut.unmatched  #398 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #398 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #398 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_13[0]  #398 (line in Coconut source)
                _coconut_case_match_check_2 = True  #398 (line in Coconut source)
        if _coconut_case_match_check_2:  #398 (line in Coconut source)
            error = _coconut_match_set_name_error  #398 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #398 (line in Coconut source)
            return throwIO(error)  #399 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #400 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #400 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Done, 'Done', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #400 (line in Coconut source)
                _coconut_case_match_check_2 = True  #400 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #400 (line in Coconut source)
            return throwIO(ValueError("hReadEntryHeader: impossible"))  #401 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #395 (line in Coconut source)
        if TYPE_CHECKING:  #395 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #395 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Next, 2)[0] or Next) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Fail, 1)[0] or Fail) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Done, 0)[0] or Done):  #395 (line in Coconut source)
                _coconut.match_already_handled()  #395 (line in Coconut source)
            else:  #395 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #395 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #395 (line in Coconut source)


@do  #404 (line in Coconut source)
@_coconut_lazy_annotated  #405 (line in Coconut source)
async def hReadEntry(handle: T.Any, offset: int) -> IO[Entry]:  #405 (line in Coconut source)
    """
    hReadEntry :: Handle -> TarEntryOffset -> IO Entry
    """  #408 (line in Coconut source)
    entry = await hReadEntryHeader(handle, offset)  #409 (line in Coconut source)
    _coconut_case_match_to_3 = entry.entryContent  #410 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #411 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #411 (line in Coconut source)
        _coconut_match_set_name_size = _coconut.unmatched  #411 (line in Coconut source)
        size = _coconut.unmatched  #411 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, NormalFile if TYPE_CHECKING or _coconut_type(NormalFile) is _coconut_type else _coconut_checkable(NormalFile)):  #411 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #411 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #411 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_match_temp_15[1]  #411 (line in Coconut source)
            _coconut_case_match_check_3 = True  #411 (line in Coconut source)
    if _coconut_case_match_check_3:  #411 (line in Coconut source)
        size = _coconut_match_set_name_size  #411 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #411 (line in Coconut source)
        return (_coconut_op_U3c_U26_U3e)(hGet(handle, size),  #412 (line in Coconut source)
            (lambda body: entry._replace(entryContent=NormalFile(body, size))))  #413 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #415 (line in Coconut source)
        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #415 (line in Coconut source)
            _coconut_match_set_name_code = _coconut.unmatched  #415 (line in Coconut source)
            _coconut_match_set_name_size = _coconut.unmatched  #415 (line in Coconut source)
            code = _coconut.unmatched  #415 (line in Coconut source)
            size = _coconut.unmatched  #415 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, OtherEntryType if TYPE_CHECKING or _coconut_type(OtherEntryType) is _coconut_type else _coconut_checkable(OtherEntryType)):  #415 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_3, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #415 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #415 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_16[0]  #415 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_16[2]  #415 (line in Coconut source)
                _coconut_case_match_check_3 = True  #415 (line in Coconut source)
        if _coconut_case_match_check_3:  #415 (line in Coconut source)
            code = _coconut_match_set_name_code  #415 (line in Coconut source)
            size = _coconut_match_set_name_size  #415 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #415 (line in Coconut source)
            return (_coconut_op_U3c_U26_U3e)(hGet(handle, size),  #416 (line in Coconut source)
                (lambda body: entry._replace(entryContent=OtherEntryType(code, body, size))))  #417 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #419 (line in Coconut source)
        return pure(entry)  #420 (line in Coconut source)



@do  #423 (line in Coconut source)
@_coconut_lazy_annotated  #424 (line in Coconut source)
async def _end_from(handle: T.Any, offset: int) -> IO[int]:  #424 (line in Coconut source)
    _coconut_case_match_to_4 = await hReadEntryHeaderOrEof(handle, offset)  #425 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #426 (line in Coconut source)
    if TYPE_CHECKING:  #426 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #426 (line in Coconut source)
        _coconut_match_set_name_after = _coconut.unmatched  #426 (line in Coconut source)
        after = _coconut.unmatched  #426 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #426 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #426 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #426 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #426 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_18[1]  #426 (line in Coconut source)
                _coconut_case_match_check_4 = True  #426 (line in Coconut source)
    if _coconut_case_match_check_4:  #426 (line in Coconut source)
        after = _coconut_match_set_name_after  #426 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #426 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((_, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #426 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #426 (line in Coconut source)
        return _end_from(handle, after)  #427 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #428 (line in Coconut source)
        if TYPE_CHECKING:  #428 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #428 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #428 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #428 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #428 (line in Coconut source)
                _coconut_case_match_check_4 = True  #428 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #428 (line in Coconut source)
            await hSeekEntryOffset(handle, offset)  #429 (line in Coconut source)
            return pure(offset)  #430 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #425 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #425 (line in Coconut source)
                _coconut.match_already_handled()  #425 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #425 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #425 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_4))[0]  #425 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #425 (line in Coconut source)
                    _coconut.match_already_handled()  #425 (line in Coconut source)
                else:  #425 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #425 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_1)  #425 (line in Coconut source)
            else:  #425 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #425 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #425 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def hSeekEndEntryOffset(handle: T.Any, index: Maybe[TarIndex]) -> IO[int]:  #433 (line in Coconut source)
    """
    hSeekEndEntryOffset :: Handle -> Maybe TarIndex -> IO TarEntryOffset
    -- goes to the end of the entries, where more can be written; without an
    --  index, that takes reading all of their headers
    """  #438 (line in Coconut source)
    _coconut_case_match_to_5 = index  #439 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #440 (line in Coconut source)
    if TYPE_CHECKING:  #440 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #440 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #440 (line in Coconut source)
        found = _coconut.unmatched  #440 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #440 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #440 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #440 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_20[0]  #440 (line in Coconut source)
            _coconut_case_match_check_5 = True  #440 (line in Coconut source)
    if _coconut_case_match_check_5:  #440 (line in Coconut source)
        found = _coconut_match_set_name_found  #440 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #440 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(hSeekEntryOffset(handle, found.end), pure(found.end))  #440 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #441 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #441 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #441 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #441 (line in Coconut source)
                _coconut_case_match_check_5 = True  #441 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #441 (line in Coconut source)
            return _coconut_tail_call_of((bind))(hFileSize(handle),  #441 (line in Coconut source)
                (lambda size: _end_from(handle, 0) if size else pure(0)))  #442 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #439 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #439 (line in Coconut source)
                _coconut.match_already_handled()  #439 (line in Coconut source)
            else:  #439 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #439 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #439 (line in Coconut source)

    raise _coconut_MatchError('match index:', _coconut_case_match_to_5)  #439 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSeekEndEntryOffset)  #433 (line in Coconut source)


__all__ = [  #446 (line in Coconut source)
    "TarEntryOffset",  #447 (line in Coconut source)
    "TarIndex",  #448 (line in Coconut source)
    "TarIndexEntry",  #449 (line in Coconut source)
    "lookup",  #450 (line in Coconut source)
    "toList",  #451 (line in Coconut source)
    "IndexBuilder",  #452 (line in Coconut source)
    "empty",  #453 (line in Coconut source)
    "nextEntryOffset",  #454 (line in Coconut source)
    "addNextEntry",  #455 (line in Coconut source)
    "skipNextEntry",  #456 (line in Coconut source)
    "finalise",  #457 (line in Coconut source)
    "unfinalise",  #458 (line in Coconut source)
    "build",  #459 (line in Coconut source)
    "indexNextEntryOffset",  #460 (line in Coconut source)
    "indexEndEntryOffset",  #461 (line in Coconut source)
    "serialise",  #462 (line in Coconut source)
    "deserialise",  #463 (line in Coconut source)
    "hSeekEntryOffset",  #464 (line in Coconut source)
    "hSeekEntryContentOffset",  #465 (line in Coconut source)
    "hReadEntryHeaderOrEof",  #466 (line in Coconut source)
    "hReadEntryHeader",  #467 (line in Coconut source)
    "hReadEntry",  #468 (line in Coconut source)
    "hSeekEndEntryOffset",  #469 (line in Coconut source)
    "TarFileEntry",  #470 (line in Coconut source)
    "TarDir"]  #471 (line in Coconut source)
