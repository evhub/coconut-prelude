#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x669c689f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Writer/Stream.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Writer.Stream (the xlsx package): writing a large workbook as it's
made, from streams of rows.

    rows = yieldMany([Row(1, {1: Cell(value=CellText("a"))}), ...])
    runConduitRes(writeXlsx(defaultSettings, rows) .| sinkFile("big.xlsx"))

The strings in the cells are collected first, which goes through the rows once
more. If that can't be done, or would take too much memory,
writeXlsxWithSharedStrings is given them: strings that aren't among those
(frozendict() if there are none) are written in their cells.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import struct as _struct  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
import zlib as _zlib  #16 (line in Coconut source)

from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.do_notation import do  #19 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.Stream import Row  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellText  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ColumnsProperties  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types import RowProperties  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SheetState  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SheetView  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types import emptyStyles  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NAMESPACES  #25 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import document  #25 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import listed  #25 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import tag  #25 (line in Coconut source)
from prelude.Codec.Xlsx.Writer import cell_element  #26 (line in Coconut source)
from prelude.Codec.Xlsx.Writer import content_types_document  #26 (line in Coconut source)
from prelude.Codec.Xlsx.Writer import relationships  #26 (line in Coconut source)
from prelude.Codec.Xlsx.Writer import row_element  #26 (line in Coconut source)
from prelude.Codec.Xlsx.Writer import shared_strings_document  #26 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #30 (line in Coconut source)
from prelude.Data.Conduit import await_  #30 (line in Coconut source)
from prelude.Data.Conduit import fuse  #30 (line in Coconut source)
from prelude.Data.Conduit import fuseUpstream  #30 (line in Coconut source)
from prelude.Data.Conduit import yield_  #30 (line in Coconut source)
from prelude.Data.Conduit.Combinators import map as mapC  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkNull  #31 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #31 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    Rows = _coconut.TypeAliasType("Rows", 'ConduitT[T.Any, Row, T.Any]')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Rows = _coconut_type_alias('Rows', 'ConduitT[T.Any, Row, T.Any]', _coconut.globals())  #33 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    Bytes = _coconut.TypeAliasType("Bytes", 'ConduitT[T.Any, bytes, _coconut_typevar_R_0]', type_params=(_coconut_typevar_R_0,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Bytes = _coconut_type_alias('Bytes', 'ConduitT[T.Any, bytes, _coconut_typevar_R_0]', _coconut.globals(), None, None, (_coconut_typevar_R_0,))  #34 (line in Coconut source)



class SheetWriteSettings(_coconut.NamedTuple("SheetWriteSettings", [("sheetView", '_coconut.typing.Sequence[SheetView]'), ("columnProperties", '_coconut.typing.Sequence[ColumnsProperties]'), ("rowProperties", 'T.Mapping[int, RowProperties]'), ("styles", 'bytes')])):  #37 (line in Coconut source)
    """
    data SheetWriteSettings
    -- the same for every sheet
    """  #46 (line in Coconut source)


    #: defaultSettings :: SheetWriteSettings
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('sheetView', 'columnProperties', 'rowProperties', 'styles')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        sheetView: _coconut.typing.Sequence[SheetView]  #37 (line in Coconut source)
        columnProperties: _coconut.typing.Sequence[ColumnsProperties]  #37 (line in Coconut source)
        rowProperties: T.Mapping[int, RowProperties]  #37 (line in Coconut source)
        styles: bytes  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sheetView, columnProperties, rowProperties, styles,) = _coconut.data_field_getters(4)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    def __new__(cls,  #37 (line in Coconut source)
        sheetView: _coconut.typing.Sequence[SheetView]=(),  #38 (line in Coconut source)
        columnProperties: _coconut.typing.Sequence[ColumnsProperties]=(),  #39 (line in Coconut source)
        rowProperties: T.Mapping[int, RowProperties]=frozendict(),  #40 (line in Coconut source)
        styles: bytes=emptyStyles):  #41 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sheetView, columnProperties, rowProperties, styles))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #37 (line in Coconut source)
        _field_defaults = {"sheetView": __new__.__defaults__[0], "columnProperties": __new__.__defaults__[1], "rowProperties": __new__.__defaults__[2], "styles": __new__.__defaults__[3]}  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sheetView', 'columnProperties', 'rowProperties', 'styles'))  #37 (line in Coconut source)

defaultSettings = SheetWriteSettings()  #50 (line in Coconut source)


# Shared strings:


def _texts(row: Row) -> T.List[str]:  #56 (line in Coconut source)
    return [  #57 (line in Coconut source)
        cell.value.text  #58 (line in Coconut source)
        for cell in row.cellRow.values()  #59 (line in Coconut source)
        if (isinstance)(cell.value, CellText)]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_texts)  #56 (line in Coconut source)


@do  #64 (line in Coconut source)
@_coconut_lazy_annotated  #65 (line in Coconut source)
async def _collect(  #65 (line in Coconut source)
    strings: _coconut.typing.Optional[T.Dict[str, int]]  #66 (line in Coconut source)
    ) -> ConduitT[Row, (_coconut.typing.Tuple[str, int]), T.Mapping[str, int]]:  #67 (line in Coconut source)
    """Each string as it's found, and in the end, all of them."""  #68 (line in Coconut source)
    row = await await_  #69 (line in Coconut source)
    # (the dict is made after the first row, so that each run has one of its own)
    known: T.Dict[str, int] = {} if strings is None else strings  #71 (line in Coconut source)
    if (isinstance)(row, Just):  #72 (line in Coconut source)
        texts = [x for x in dict.fromkeys(_texts(row.x)) if x not in known]  #73 (line in Coconut source)
        new = list(zip(texts, count(len(known))))  #74 (line in Coconut source)
        known.update(new)  # NOQA (only this run of it has them)  #75 (line in Coconut source)
        await yieldMany(new)  #76 (line in Coconut source)
        return _collect(known)  #77 (line in Coconut source)
    return pure(frozendict(known))  #78 (line in Coconut source)


#: sharedStringsStream :: Monad m => ConduitT Row (Text, Int) m (Map Text Int)
#: -- each string with its number, the first time that it's in a cell

sharedStringsStream: ConduitT[Row, (_coconut.typing.Tuple[str, int]), T.Mapping[str, int]] = _collect(None)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)

#: sharedStrings :: Monad m => ConduitT Row b m (Map Text Int)
sharedStrings: ConduitT[Row, T.Any, T.Mapping[str, int]] = fuseUpstream(  #86 (line in Coconut source)
    sharedStringsStream, sinkNull)  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


# Files:


class _Written(_coconut.NamedTuple("_Written", [("name", 'bytes'), ("crc", 'int'), ("size", 'int'), ("packed", 'int'), ("start", 'int')])):  #94 (line in Coconut source)
    """A file that's in the archive already."""  #95 (line in Coconut source)


    # (what comes before a file's contents, when how large they are isn't known yet)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('name', 'crc', 'size', 'packed', 'start')  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        name: bytes  #94 (line in Coconut source)
        crc: int  #94 (line in Coconut source)
        size: int  #94 (line in Coconut source)
        packed: int  #94 (line in Coconut source)
        start: int  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, crc, size, packed, start,) = _coconut.data_field_getters(5)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'crc', 'size', 'packed', 'start'))  #94 (line in Coconut source)

_FLAGS = 0x808  #99 (line in Coconut source)
_DATE = 0x21  #100 (line in Coconut source)


@do  #103 (line in Coconut source)
@_coconut_lazy_annotated  #104 (line in Coconut source)
async def _compressed(compressor: T.Any, file: _Written) -> Bytes[_Written]:  #104 (line in Coconut source)
    """Compresses what comes in, and counts it."""  #105 (line in Coconut source)
    chunk: Maybe[bytes] = await await_  #106 (line in Coconut source)
    bs = chunk.x if (isinstance)(chunk, Just) else b""  #107 (line in Coconut source)
    packed = compressor.compress(bs) if (isinstance)(chunk, Just) else compressor.flush()  #108 (line in Coconut source)
    counted = file._replace(  #109 (line in Coconut source)
        crc=_zlib.crc32(bs, file.crc),  #110 (line in Coconut source)
        size=file.size + len(bs),  #111 (line in Coconut source)
        packed=file.packed + len(packed))  #112 (line in Coconut source)
    if packed:  #114 (line in Coconut source)
        await yield_(packed)  #115 (line in Coconut source)
    return _compressed(compressor, counted) if (isinstance)(chunk, Just) else pure(counted)  #116 (line in Coconut source)



@do  #119 (line in Coconut source)
@_coconut_lazy_annotated  #120 (line in Coconut source)
async def _file(name: str, contents: Bytes[T.Any], start: int) -> Bytes[(_coconut.typing.Tuple[_Written, int])]:  #120 (line in Coconut source)
    """A file, and where the next one starts."""  #121 (line in Coconut source)
    encoded = name.encode()  #122 (line in Coconut source)
    await yield_(  #123 (line in Coconut source)
        _struct.pack(  #124 (line in Coconut source)
            "<4s5H3L2H", b"PK\3\4", 20, _FLAGS, 8, 0, _DATE, 0, 0, 0, len(encoded), 0  #125 (line in Coconut source)
        ) + encoded)  #126 (line in Coconut source)
    compressor = _zlib.compressobj(-1, _zlib.DEFLATED, -15)  #128 (line in Coconut source)
    file: _Written = await fuse(  #129 (line in Coconut source)
        contents, _compressed(compressor, _Written(encoded, 0, 0, 0, start)))  #130 (line in Coconut source)
    await yield_(_struct.pack("<4s3L", b"PK\7\10", file.crc, file.packed, file.size))  #132 (line in Coconut source)
    return pure((file, start + 30 + len(encoded) + file.packed + 16))  #133 (line in Coconut source)



def _directory(files: T.List[_Written], start: int) -> bytes:  #136 (line in Coconut source)
    """The end of the archive, which says where its files are."""  #137 (line in Coconut source)
    entries = b"".join([  #138 (line in Coconut source)
        _struct.pack(  #139 (line in Coconut source)
            "<4s6H3L5H2L",  #140 (line in Coconut source)
            b"PK\1\2", 20, 20, _FLAGS, 8, 0, _DATE,  #141 (line in Coconut source)
            file.crc, file.packed, file.size,  #142 (line in Coconut source)
            len(file.name), 0, 0, 0, 0, 0, file.start  #143 (line in Coconut source)
        ) + file.name  #144 (line in Coconut source)
        for file in files])  #145 (line in Coconut source)
    return entries + _struct.pack(  #147 (line in Coconut source)
        "<4s4H2LH", b"PK\5\6", 0, 0, len(files), len(files), len(entries), start, 0)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #136 (line in Coconut source)


@do  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
async def _archive(  #153 (line in Coconut source)
    files: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Bytes[T.Any]])],  #154 (line in Coconut source)
    done: T.List[_Written],  #155 (line in Coconut source)
    start: int  #156 (line in Coconut source)
    ) -> Bytes[int]:  #157 (line in Coconut source)
    """Every file, and then how large it all is."""  #158 (line in Coconut source)
    _coconut_case_match_to_0 = files  #159 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #160 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #160 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #160 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #160 (line in Coconut source)
        name = _coconut.unmatched  #160 (line in Coconut source)
        contents = _coconut.unmatched  #160 (line in Coconut source)
        rest = _coconut.unmatched  #160 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #160 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #160 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #160 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #160 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_0[1]  #160 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.list(_coconut_case_match_to_0)[1:]  #160 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_1  #160 (line in Coconut source)
            _coconut_case_match_check_0 = True  #160 (line in Coconut source)
    if _coconut_case_match_check_0:  #160 (line in Coconut source)
        name = _coconut_match_set_name_name  #160 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #160 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #160 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #160 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(name, contents)] + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
        file, next_start = await _file(name, contents, start)  #161 (line in Coconut source)
        return _archive(rest, [*done, file], next_start)  #162 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #163 (line in Coconut source)
        directory = _directory(done, start)  #164 (line in Coconut source)
        await yield_(directory)  #165 (line in Coconut source)
        return pure(start + len(directory))  #166 (line in Coconut source)


# Sheets:



@do  #172 (line in Coconut source)
@_coconut_lazy_annotated  #173 (line in Coconut source)
async def _sheet(  #173 (line in Coconut source)
    settings: SheetWriteSettings,  #174 (line in Coconut source)
    shared: T.Mapping[str, int],  #175 (line in Coconut source)
    rows: Rows  #176 (line in Coconut source)
    ) -> Bytes[Unit]:  #177 (line in Coconut source)
    views = [view.__toXML__("sheetView") for view in settings.sheetView]  #178 (line in Coconut source)
    columns = [x.__toXML__("col") for x in settings.columnProperties]  #179 (line in Coconut source)
    await yield_(  #180 (line in Coconut source)
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'.encode()  #181 (line in Coconut source)
        + f'<worksheet xmlns="{NAMESPACES[""]}">'.encode()  #182 (line in Coconut source)
        + (  #183 (line in Coconut source)
            listed("sheetViews", views) + listed("cols", columns) + "<sheetData>"  #184 (line in Coconut source)
        ).encode())  #185 (line in Coconut source)
    await fuse(rows, mapC(_coconut_base_compose(_coconut_partial(_row, settings, shared), (((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), 0, False))))  #187 (line in Coconut source)
    return yield_(b"</sheetData></worksheet>")  #188 (line in Coconut source)



@_coconut_tco  #191 (line in Coconut source)
def _row(settings: SheetWriteSettings, shared: T.Mapping[str, int], row: Row) -> str:  #191 (line in Coconut source)
    return _coconut_tail_call_of(row_element)(  #192 (line in Coconut source)
        row.rowIndex,  #193 (line in Coconut source)
        settings.rowProperties.get(row.rowIndex, RowProperties()), *[  #194 (line in Coconut source)
            cell_element(row.rowIndex, column, cell, shared)  #196 (line in Coconut source)
            for column, cell in sorted(row.cellRow.items(), key=_coconut.operator.itemgetter((0)))  #197 (line in Coconut source)
            if cell.value is not None  #198 (line in Coconut source)
            or cell.style is not None  #199 (line in Coconut source)
            or cell.formula is not None])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #191 (line in Coconut source)


class WriteXlsxConfig(_coconut.NamedTuple("WriteXlsxConfig", [("writeSettings", 'SheetWriteSettings'), ("sharedStringsMap", '_coconut.typing.Optional[T.Mapping[str, int]]'), ("infosAndConduits", '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[str, SheetState]), Rows])]')])):  #205 (line in Coconut source)
    """
    data WriteXlsxConfig m
    """  #212 (line in Coconut source)


    #: defWriteXlsxConfig :: WriteXlsxConfig m
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('writeSettings', 'sharedStringsMap', 'infosAndConduits')  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        writeSettings: SheetWriteSettings  #205 (line in Coconut source)
        sharedStringsMap: _coconut.typing.Optional[T.Mapping[str, int]]  #205 (line in Coconut source)
        infosAndConduits: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[str, SheetState]), Rows])]  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (writeSettings, sharedStringsMap, infosAndConduits,) = _coconut.data_field_getters(3)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    def __new__(cls,  #205 (line in Coconut source)
        writeSettings: SheetWriteSettings=defaultSettings,  #206 (line in Coconut source)
        sharedStringsMap: _coconut.typing.Optional[T.Mapping[str, int]]=None,  #207 (line in Coconut source)
        infosAndConduits: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[str, SheetState]), Rows])]=()):  #208 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (writeSettings, sharedStringsMap, infosAndConduits))  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #205 (line in Coconut source)
        _field_defaults = {"writeSettings": __new__.__defaults__[0], "sharedStringsMap": __new__.__defaults__[1], "infosAndConduits": __new__.__defaults__[2]}  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('writeSettings', 'sharedStringsMap', 'infosAndConduits'))  #205 (line in Coconut source)

defWriteXlsxConfig = WriteXlsxConfig()  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def setWriteSettings(  #219 (line in Coconut source)
    settings: SheetWriteSettings,  #220 (line in Coconut source)
    config: WriteXlsxConfig  #221 (line in Coconut source)
    ) -> WriteXlsxConfig:  #222 (line in Coconut source)
    """
    setWriteSettings :: SheetWriteSettings -> WriteXlsxConfig m -> WriteXlsxConfig m
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(writeSettings=settings)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWriteSettings)  #219 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def setSharedStringsMap(  #229 (line in Coconut source)
    strings: _coconut.typing.Optional[T.Mapping[str, int]],  #230 (line in Coconut source)
    config: WriteXlsxConfig  #231 (line in Coconut source)
    ) -> WriteXlsxConfig:  #232 (line in Coconut source)
    """
    setSharedStringsMap :: Maybe (Map Text Int) -> WriteXlsxConfig m -> WriteXlsxConfig m
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(sharedStringsMap=strings)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSharedStringsMap)  #229 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def setNameInfosAndConduits(  #239 (line in Coconut source)
    sheets: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[str, SheetState]), Rows])],  #240 (line in Coconut source)
    config: WriteXlsxConfig  #241 (line in Coconut source)
    ) -> WriteXlsxConfig:  #242 (line in Coconut source)
    """
    setNameInfosAndConduits :: [((Text, SheetState), ConduitT () Row m ())] -> WriteXlsxConfig m -> WriteXlsxConfig m
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(infosAndConduits=sheets)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNameInfosAndConduits)  #239 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def setNamesAndConduits(  #249 (line in Coconut source)
    sheets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Rows])],  #250 (line in Coconut source)
    config: WriteXlsxConfig  #251 (line in Coconut source)
    ) -> WriteXlsxConfig:  #252 (line in Coconut source)
    """
    setNamesAndConduits :: [(Text, ConduitT () Row m ())] -> WriteXlsxConfig m -> WriteXlsxConfig m
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(config._replace)(  #256 (line in Coconut source)
        infosAndConduits=[((name, "visible"), rows) for name, rows in sheets])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNamesAndConduits)  #249 (line in Coconut source)


def _paths(config: WriteXlsxConfig) -> T.List[str]:  #261 (line in Coconut source)
    return [f"xl/worksheets/sheet{i}.xml" for i, _ in enumerate(config.infosAndConduits, 1)]  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths)  #261 (line in Coconut source)


def _small_files(  #265 (line in Coconut source)
    config: WriteXlsxConfig,  #266 (line in Coconut source)
    strings: T.Mapping[str, int]  #267 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[str, bytes])]:  #268 (line in Coconut source)
    """Everything apart from the sheets."""  #269 (line in Coconut source)
    sml = "application/vnd.openxmlformats-officedocument.spreadsheetml."  #270 (line in Coconut source)
    relations = "application/vnd.openxmlformats-package.relationships+xml"  #271 (line in Coconut source)
    sheets = [  #272 (line in Coconut source)
        tag("sheet", {  #273 (line in Coconut source)
            "name": name, "sheetId": i,  #274 (line in Coconut source)
            "state": None if state == "visible" else state, "r:id": f"rId{i + 2}"})  #275 (line in Coconut source)
        for i, ((name, state), _) in enumerate(config.infosAndConduits, 1)]  #277 (line in Coconut source)
    return [  #279 (line in Coconut source)
        ("[Content_Types].xml", content_types_document([  #280 (line in Coconut source)
            ("xl/workbook.xml", sml + "sheet.main+xml"),  #281 (line in Coconut source)
            ("xl/sharedStrings.xml", sml + "sharedStrings+xml"),  #282 (line in Coconut source)
            ("xl/styles.xml", sml + "styles+xml"),  #283 (line in Coconut source)
            *[(path, sml + "worksheet+xml") for path in _paths(config)],  #284 (line in Coconut source)
            ("xl/_rels/workbook.xml.rels", relations),  #285 (line in Coconut source)
            ("_rels/.rels", relations)])),  #286 (line in Coconut source)
        ("_rels/.rels", relationships([("rId1", "officeDocument", "xl/workbook.xml"),])),  #288 (line in Coconut source)
        ("xl/workbook.xml", document("= r", "workbook", {}, listed("sheets", sheets))),  #289 (line in Coconut source)
        ("xl/_rels/workbook.xml.rels", relationships([  #290 (line in Coconut source)
            ("rId1", "sharedStrings", "sharedStrings.xml"),  #291 (line in Coconut source)
            ("rId2", "styles", "styles.xml"), *[  #292 (line in Coconut source)
                (f"rId{i}", "worksheet", path[len("xl/"):])  #294 (line in Coconut source)
                for i, path in enumerate(_paths(config), 3)]])),  #295 (line in Coconut source)
        ("xl/styles.xml", config.writeSettings.styles),  #298 (line in Coconut source)
        ("xl/sharedStrings.xml", shared_strings_document(  #299 (line in Coconut source)
            sorted(strings.keys(), key=strings.__getitem__)))]  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_small_files)  #265 (line in Coconut source)


@do  #305 (line in Coconut source)
@_coconut_lazy_annotated  #306 (line in Coconut source)
async def _one_after_another(streams: _coconut.typing.Sequence[Rows]) -> Rows:  #306 (line in Coconut source)
    _coconut_case_match_to_1 = streams  #307 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #308 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #308 (line in Coconut source)
        _coconut_match_set_name_rows = _coconut.unmatched  #308 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #308 (line in Coconut source)
        rows = _coconut.unmatched  #308 (line in Coconut source)
        rest = _coconut.unmatched  #308 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #308 (line in Coconut source)
        _coconut_match_set_name_rows = _coconut_case_match_to_1[0]  #308 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.list(_coconut_case_match_to_1)[1:]  #308 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_match_temp_2  #308 (line in Coconut source)
        _coconut_case_match_check_1 = True  #308 (line in Coconut source)
    if _coconut_case_match_check_1:  #308 (line in Coconut source)
        rows = _coconut_match_set_name_rows  #308 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #308 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #308 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [rows] + rest\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #308 (line in Coconut source)
        await rows  #309 (line in Coconut source)
        return _one_after_another(rest)  #310 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #311 (line in Coconut source)
        return pure(())  #312 (line in Coconut source)



@do  #315 (line in Coconut source)
@_coconut_lazy_annotated  #316 (line in Coconut source)
async def writeXlsxWithConfig(config: WriteXlsxConfig) -> Bytes[int]:  #316 (line in Coconut source)
    """
    writeXlsxWithConfig :: (MonadThrow m, PrimMonad m) => WriteXlsxConfig m -> ConduitT () ByteString m Word64
    """  #319 (line in Coconut source)
    given = config.sharedStringsMap  #320 (line in Coconut source)
    strings: T.Mapping[str, int] = await (  #321 (line in Coconut source)
        fuse(  #322 (line in Coconut source)
            _one_after_another([rows for _, rows in config.infosAndConduits]),  #323 (line in Coconut source)
            sharedStrings)  #324 (line in Coconut source)
        if given is None  #326 (line in Coconut source)
        else pure(given))  #327 (line in Coconut source)
    return _archive([*[  #329 (line in Coconut source)
                (name, yield_(contents))  #332 (line in Coconut source)
                for name, contents in _small_files(config, strings)], *[  #333 (line in Coconut source)
                (path, _sheet(config.writeSettings, strings, rows))  #336 (line in Coconut source)
                for path, (_, rows) in zip(_paths(config), config.infosAndConduits)]]  #337 (line in Coconut source)
            , [], 0)  #338 (line in Coconut source)



@_coconut_tco  #345 (line in Coconut source)
def writeXlsx(settings: SheetWriteSettings, rows: Rows) -> Bytes[int]:  #345 (line in Coconut source)
    """
    writeXlsx :: (MonadThrow m, PrimMonad m) => SheetWriteSettings -> ConduitT () Row m () -> ConduitT () ByteString m Word64
    -- with one sheet; the result is how large the file is
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(writeXlsxMultipleSheets)(settings, [("Sheet1", rows),])  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeXlsx)  #345 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def writeXlsxMultipleSheets(  #353 (line in Coconut source)
    settings: SheetWriteSettings,  #354 (line in Coconut source)
    sheets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Rows])]  #355 (line in Coconut source)
    ) -> Bytes[int]:  #356 (line in Coconut source)
    """
    writeXlsxMultipleSheets :: (MonadThrow m, PrimMonad m) => SheetWriteSettings -> [(Text, ConduitT () Row m ())] -> ConduitT () ByteString m Word64
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(writeXlsxWithConfig)(setNamesAndConduits(sheets, WriteXlsxConfig(settings)))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeXlsxMultipleSheets)  #353 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def writeXlsxWithSharedStrings(  #363 (line in Coconut source)
    settings: SheetWriteSettings,  #364 (line in Coconut source)
    strings: T.Mapping[str, int],  #365 (line in Coconut source)
    sheets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Rows])]  #366 (line in Coconut source)
    ) -> Bytes[int]:  #367 (line in Coconut source)
    """
    writeXlsxWithSharedStrings :: (MonadThrow m, PrimMonad m) => SheetWriteSettings -> Map Text Int -> [(Text, ConduitT () Row m ())] -> ConduitT () ByteString m Word64
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(writeXlsxWithConfig)(  #371 (line in Coconut source)
        setNamesAndConduits(sheets, WriteXlsxConfig(settings, strings)))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeXlsxWithSharedStrings)  #363 (line in Coconut source)


__all__ = [  #376 (line in Coconut source)
    "Rows",  #377 (line in Coconut source)
    "Bytes",  #378 (line in Coconut source)
    "SheetWriteSettings",  #379 (line in Coconut source)
    "defaultSettings",  #380 (line in Coconut source)
    "sharedStringsStream",  #381 (line in Coconut source)
    "sharedStrings",  #382 (line in Coconut source)
    "WriteXlsxConfig",  #383 (line in Coconut source)
    "defWriteXlsxConfig",  #384 (line in Coconut source)
    "setWriteSettings",  #385 (line in Coconut source)
    "setSharedStringsMap",  #386 (line in Coconut source)
    "setNameInfosAndConduits",  #387 (line in Coconut source)
    "setNamesAndConduits",  #388 (line in Coconut source)
    "writeXlsxWithConfig",  #389 (line in Coconut source)
    "writeXlsx",  #390 (line in Coconut source)
    "writeXlsxMultipleSheets",  #391 (line in Coconut source)
    "writeXlsxWithSharedStrings"]  #392 (line in Coconut source)
