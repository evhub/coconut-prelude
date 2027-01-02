#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2f08bc2f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Parser/Stream.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Parser.Stream (the xlsx package): reading a large sheet one row at a
time, without ever having all of it in memory (apart from the strings that its
cells share).

    @do
    async def numbers() -> XlsxM[Unit]:
        sheet = await makeIndexFromName("Numbers")
        return readSheet(sheet.x, item => print(item.row.cellRow))

    runXlsxM("big.xlsx", numbers())

The cells have their styles, values, and formulas, but no comments, which are
in another file.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
import zipfile as _zipfile  #18 (line in Coconut source)
from xml.etree import ElementTree as _ET  #19 (line in Coconut source)

from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import InvalidFile  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import InvalidZipArchive  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import MissingFile  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import Relations  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import relations_from  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import relations_path  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import row_from  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Parser import shared_strings_from  #24 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Cell  #28 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellValue  #28 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SheetState  #28 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #29 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Invalid  #29 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import children  #29 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element  #29 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import is_named  #29 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element_or  #29 (line in Coconut source)
from prelude.Control.Exception import bracket  #32 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #33 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #34 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #34 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #35 (line in Coconut source)

_WORKBOOK = "xl/workbook.xml"  #37 (line in Coconut source)


class Row(_coconut.NamedTuple("Row", [("rowIndex", 'int'), ("cellRow", 'T.Mapping[int, Cell]')])):  #40 (line in Coconut source)
    """
    data Row
    -- a row's number, and its cells by their columns' numbers
    """  #44 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('rowIndex', 'cellRow')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        rowIndex: int  #40 (line in Coconut source)
        cellRow: T.Mapping[int, Cell]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rowIndex, cellRow,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rowIndex', 'cellRow'))  #40 (line in Coconut source)

class SheetItem(_coconut.NamedTuple("SheetItem", [("sheetIndex", 'int'), ("row", 'Row')])):  #47 (line in Coconut source)
    """data SheetItem"""  #48 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('sheetIndex', 'row')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        sheetIndex: int  #47 (line in Coconut source)
        row: Row  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sheetIndex, row,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sheetIndex', 'row'))  #47 (line in Coconut source)

class SheetIndex(_coconut.NamedTuple("SheetIndex", [("sheetId", 'int')])):  #51 (line in Coconut source)
    """
    newtype SheetIndex
    -- makeIndex or makeIndexFromName makes one
    """  #55 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('sheetId',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        sheetId: int  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sheetId,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sheetId',))  #51 (line in Coconut source)

class SheetIdentifier(_coconut.NamedTuple("SheetIdentifier", [("refId", 'str'), ("sheetId", 'int')])):  #58 (line in Coconut source)
    """data SheetIdentifier"""  #59 (line in Coconut source)


    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('refId', 'sheetId')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        refId: str  #58 (line in Coconut source)
        sheetId: int  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (refId, sheetId,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('refId', 'sheetId'))  #58 (line in Coconut source)

class SheetInfo(_coconut.NamedTuple("SheetInfo", [("name", 'str'), ("relId", 'str'), ("sheetId", 'int'), ("sheetIndex", 'int'), ("state", 'SheetState')])):  #62 (line in Coconut source)
    """data SheetInfo"""  #63 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('name', 'relId', 'sheetId', 'sheetIndex', 'state')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        name: str  #62 (line in Coconut source)
        relId: str  #62 (line in Coconut source)
        sheetId: int  #62 (line in Coconut source)
        sheetIndex: int  #62 (line in Coconut source)
        state: SheetState  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, relId, sheetId, sheetIndex, state,) = _coconut.data_field_getters(5)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'relId', 'sheetId', 'sheetIndex', 'state'))  #62 (line in Coconut source)

class WorkbookInfo(_coconut.NamedTuple("WorkbookInfo", [("sheets", '_coconut.typing.Sequence[SheetInfo]')])):  #66 (line in Coconut source)
    """data WorkbookInfo"""  #67 (line in Coconut source)


    # (what's read from the file is only read once, when it's needed)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('sheets',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        sheets: _coconut.typing.Sequence[SheetInfo]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sheets,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sheets',))  #66 (line in Coconut source)

class _File(_coconut.NamedTuple("_File", [("archive", '_zipfile.ZipFile'), ("info", '_coconut.typing.Callable[[], WorkbookInfo]'), ("relations", '_coconut.typing.Callable[[], Relations]'), ("shared", '_coconut.typing.Callable[[], T.List[CellValue]]')])):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('archive', 'info', 'relations', 'shared')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        archive: _zipfile.ZipFile  #71 (line in Coconut source)
        info: _coconut.typing.Callable[[], WorkbookInfo]  #71 (line in Coconut source)
        relations: _coconut.typing.Callable[[], Relations]  #71 (line in Coconut source)
        shared: _coconut.typing.Callable[[], T.List[CellValue]]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (archive, info, relations, shared,) = _coconut.data_field_getters(4)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('archive', 'info', 'relations', 'shared'))  #71 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #79 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_fields_XlsxM(_coconut.typing.Tuple['ReaderT[_File, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #79 (line in Coconut source)
        __match_args__ = ('unXlsxM',)  #79 (line in Coconut source)
        def __new__(cls, unXlsxM: 'ReaderT[_File, IO, _coconut_typevar_A_0]'):  #79 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def unXlsxM(self) -> 'ReaderT[_File, IO, _coconut_typevar_A_0]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_XlsxM(_coconut.NamedTuple("XlsxM", [("unXlsxM", 'ReaderT[_File, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #79 (line in Coconut source)
        __slots__ = ()  #79 (line in Coconut source)
class XlsxM(_coconut_data_fields_XlsxM[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #79 (line in Coconut source)
    """
    newtype XlsxM a
    -- an action on an open workbook; liftIO puts an IO action into one
    """  #83 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('unXlsxM',)  #79 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        unXlsxM: ReaderT[_File, IO, _coconut_typevar_A_0]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unXlsxM,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #79 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #79 (line in Coconut source)
        __iter_getitem__ = None  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unXlsxM',))  #79 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)

def _parsed(path: str, read: _coconut.typing.Callable[[], _coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #86 (line in Coconut source)
    try:  #87 (line in Coconut source)
        return read()  #88 (line in Coconut source)
    except (_ET.ParseError, Invalid) as err:  #89 (line in Coconut source)
        raise InvalidFile(path, str(err)) from err  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _root(archive: _zipfile.ZipFile, path: str) -> _coconut.typing.Optional[Element]:  #93 (line in Coconut source)
    if path not in archive.namelist():  #94 (line in Coconut source)
        return None  #93 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(path, lambda: _ET.fromstring(archive.read(path)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #93 (line in Coconut source)


def _sheet_info(i: int, element: Element) -> SheetInfo:  #99 (line in Coconut source)
    return SheetInfo(  #99 (line in Coconut source)
        in_element(element, "name", str),  #100 (line in Coconut source)
        in_element(element, "r:id", str),  #101 (line in Coconut source)
        in_element(element, "sheetId", int),  #102 (line in Coconut source)
        i,  #103 (line in Coconut source)
        in_element_or(element, "state", SheetState, "visible"))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sheet_info)  #99 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _workbook_info(archive: _zipfile.ZipFile) -> WorkbookInfo:  #108 (line in Coconut source)
    root = _root(archive, _WORKBOOK)  #109 (line in Coconut source)
    if root is None:  #110 (line in Coconut source)
        raise MissingFile(_WORKBOOK)  #111 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(_WORKBOOK, lambda: WorkbookInfo([  #112 (line in Coconut source)
        _sheet_info(i, el) for i, el in enumerate(children(root, "sheets", "sheet"))]))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_workbook_info)  #108 (line in Coconut source)


def _opened(path: str) -> _File:  #117 (line in Coconut source)
    try:  #118 (line in Coconut source)
        archive = _zipfile.ZipFile(path)  #119 (line in Coconut source)
    except _zipfile.BadZipFile as err:  #120 (line in Coconut source)
        raise InvalidZipArchive(str(err)) from err  #121 (line in Coconut source)
    return _File(  #122 (line in Coconut source)
        archive,  #123 (line in Coconut source)
        memoize(None)(lambda: _workbook_info(archive)),  #124 (line in Coconut source)
        memoize(None)(lambda: _parsed(_WORKBOOK, lambda: (  #125 (line in Coconut source)
            relations_from(_WORKBOOK, _root(archive, relations_path(_WORKBOOK)))))),  #126 (line in Coconut source)
        memoize(None)(lambda: _parsed("xl/sharedStrings.xml", lambda: (  #128 (line in Coconut source)
            shared_strings_from(_root(archive, "xl/sharedStrings.xml"))))))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #117 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def runXlsxM(path: str, act: XlsxM[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #134 (line in Coconut source)
    """
    runXlsxM :: MonadIO m => FilePath -> XlsxM a -> m a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #138 (line in Coconut source)
        IO(_coconut_partial(_opened, path)),  #139 (line in Coconut source)
        lambda file: IO(lambda: file.archive.close()),  #140 (line in Coconut source)
        lambda file: runReaderT(XlsxM.resolve(act).unXlsxM, file))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runXlsxM)  #134 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #145 (line in Coconut source)

def _with_file(func: _coconut.typing.Callable[[_File], IO[_coconut_typevar_A_3]]) -> XlsxM[_coconut_typevar_A_3]:  #145 (line in Coconut source)
    return XlsxM(ReaderT(func))  #145 (line in Coconut source)


#: getWorkbookInfo :: XlsxM WorkbookInfo
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_file)  #145 (line in Coconut source)


getWorkbookInfo: XlsxM[WorkbookInfo] = _with_file(lambda file: IO(file.info))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)

#: getOrParseSharedStringss :: XlsxM (Vector Text)
#: -- the strings that cells share, which can also be CellRich here
getOrParseSharedStringss: XlsxM[T.List[CellValue]] = _with_file(lambda file: IO(file.shared))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


# Rows:


class _Reading(_coconut.NamedTuple("_Reading", [("rows", '_coconut.typing.Optional[Element]'), ("number", 'int'), ("found", '_coconut.typing.Optional[Row]')])):  #159 (line in Coconut source)
    """The element that rows are in, the last row's number, and the row that was just read."""  #160 (line in Coconut source)


    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('rows', 'number', 'found')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        rows: _coconut.typing.Optional[Element]  #159 (line in Coconut source)
        number: int  #159 (line in Coconut source)
        found: _coconut.typing.Optional[Row]  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows, number, found,) = _coconut.data_field_getters(3)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows', 'number', 'found'))  #159 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def _on_event(shared: _coconut.typing.Sequence[CellValue], before: _Reading, event: (_coconut.typing.Tuple[str, Element])) -> _Reading:  #163 (line in Coconut source)
    kind, element = event  #164 (line in Coconut source)
    if kind == "start":  #165 (line in Coconut source)
        return _coconut_tail_call_of(before._replace)(  #166 (line in Coconut source)
            rows=element if (is_named)(element, "sheetData") else before.rows, found=None)  #167 (line in Coconut source)
    if before.rows is None or not (is_named)(element, "row"):  #169 (line in Coconut source)
        return _coconut_tail_call_of(before._replace)(found=None)  #170 (line in Coconut source)
    number, _, cells = row_from(shared, before.number, element)  #171 (line in Coconut source)
    before.rows.clear()  # NOQA (so that what has been read isn't kept)  #172 (line in Coconut source)
    return _Reading(  #173 (line in Coconut source)
        before.rows,  #174 (line in Coconut source)
        number,  #175 (line in Coconut source)
        Row(number, frozendict({read.place[1]: read.cell for read in cells})))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_event)  #163 (line in Coconut source)


def _rows(shared: _coconut.typing.Sequence[CellValue], contents: T.IO[bytes]) -> _coconut.typing.Iterable[Row]:  #180 (line in Coconut source)
    """The rows that aren't empty, each of them read when it's asked for."""  #181 (line in Coconut source)
    return (  #182 (line in Coconut source)
        (T.cast)(T.Any,  #187 (line in Coconut source)
        (filter)(lambda row: row is not None and len(row.cellRow) > 0,  #186 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.found) if TYPE_CHECKING else _coconut.operator.attrgetter("found")),  #185 (line in Coconut source)
        (_coconut_complex_partial(scan, {0: _coconut_partial(_on_event, shared), 2: _Reading(None, 0, None)}, 3, ()))(  #184 (line in Coconut source)
        _ET.iterparse(contents, events=("start", "end")))))))  #183 (line in Coconut source)


# (mapM_ would read all of them first)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #180 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _each(inner: _coconut.typing.Callable[[Row], IO[T.Any]], rows: T.Iterator[Row]) -> IO[Unit]:  #192 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: next(rows, None)).__bind__)(lambda row: (  #193 (line in Coconut source)
        IO.__pure__(()) if row is None else inner(row).__bind__(lambda _: _each(inner, rows))))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #192 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def _in_sheet(  #198 (line in Coconut source)
    identifier: SheetIdentifier,  #199 (line in Coconut source)
    use: _coconut.typing.Callable[[T.List[CellValue], T.IO[bytes]], IO[_coconut_typevar_A_4]]  #200 (line in Coconut source)
    ) -> XlsxM[Maybe[_coconut_typevar_A_4]]:  #201 (line in Coconut source)
    """Does something with a sheet's file, if there is one."""  #202 (line in Coconut source)

    @_coconut_tco  #204 (line in Coconut source)
    def go(file: _File) -> T.Any:  #204 (line in Coconut source)
        _, path = file.relations().files.get(identifier.refId, ("", ""))  #205 (line in Coconut source)
        if path not in file.archive.namelist():  #206 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: nothing)  #207 (line in Coconut source)
        return _coconut_tail_call_of(bracket)(  #208 (line in Coconut source)
            IO(lambda: file.archive.open(path)),  #209 (line in Coconut source)
            lambda contents: IO(contents.close),  #210 (line in Coconut source)
            lambda contents: use(file.shared(), contents).__fmap__(Just))  #211 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"_File": lambda: _File, "T": lambda: T})  #204 (line in Coconut source)


    return _coconut_tail_call_of(_with_file)(lambda file: IO(lambda: file).__bind__(go))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_sheet)  #198 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def readSheetIdentifier(  #217 (line in Coconut source)
    identifier: SheetIdentifier,  #218 (line in Coconut source)
    inner: _coconut.typing.Callable[[Row], IO[T.Any]]  #219 (line in Coconut source)
    ) -> XlsxM[bool]:  #220 (line in Coconut source)
    """
    readSheetIdentifier :: SheetIdentifier -> (Row -> IO ()) -> XlsxM Bool
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_in_sheet(  #224 (line in Coconut source)
        identifier, lambda shared, contents: _each(inner, iter(_rows(shared, contents)))  #225 (line in Coconut source)
        ).__fmap__)(_coconut.operator.methodcaller("__ne__", nothing))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSheetIdentifier)  #217 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def readSheet(index: SheetIndex, inner: _coconut.typing.Callable[[SheetItem], IO[T.Any]]) -> XlsxM[bool]:  #229 (line in Coconut source)
    """
    readSheet :: SheetIndex -> (SheetItem -> IO ()) -> XlsxM Bool
    -- does something with each row that isn't empty; the result is whether
    -- there is such a sheet
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(makeIdentifierFromId(index.sheetId).__bind__)(lambda found: (  #235 (line in Coconut source)
        readSheetIdentifier(found.x, lambda row: inner(SheetItem(index.sheetId, row)))  #236 (line in Coconut source)
        if (isinstance)(found, Just)  #237 (line in Coconut source)
        else XlsxM.over(pure(False))))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSheet)  #229 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def collectItems(index: SheetIndex) -> XlsxM[T.List[SheetItem]]:  #242 (line in Coconut source)
    """
    collectItems :: SheetIndex -> XlsxM [SheetItem]
    -- all of its rows at once
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(makeIdentifierFromId(index.sheetId).__bind__)(lambda found: (  #247 (line in Coconut source)
        _in_sheet(found.x, lambda shared, contents: IO(lambda: [  #248 (line in Coconut source)
            SheetItem(index.sheetId, row) for row in _rows(shared, contents)  #249 (line in Coconut source)
        ])).__fmap__(_coconut_partial(maybe, [], ident))  #250 (line in Coconut source)
        if (isinstance)(found, Just)  #251 (line in Coconut source)
        else XlsxM.over(pure([]))))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collectItems)  #242 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def countRowsInSheet(index: SheetIndex) -> XlsxM[Maybe[int]]:  #256 (line in Coconut source)
    """
    countRowsInSheet :: SheetIndex -> XlsxM (Maybe Int)
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(makeIdentifierFromId(index.sheetId).__bind__)(lambda found: (  #260 (line in Coconut source)
        _in_sheet(found.x, lambda _, contents: IO(lambda: _count_rows(contents)))  #261 (line in Coconut source)
        if (isinstance)(found, Just)  #262 (line in Coconut source)
        else XlsxM.over(pure(nothing))))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countRowsInSheet)  #256 (line in Coconut source)


def _count_rows(contents: T.IO[bytes]) -> int:  #267 (line in Coconut source)
    return ((sum)(  #270 (line in Coconut source)
        _is_row(event[1]) for event in  #269 (line in Coconut source)
        _ET.iterparse(contents, events=("end",))))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count_rows)  #267 (line in Coconut source)


def _is_row(element: Element) -> bool:  #274 (line in Coconut source)
    if not (is_named)(element, "row"):  #275 (line in Coconut source)
        return False  #276 (line in Coconut source)
    element.clear()  # NOQA (so that what has been counted isn't kept)  #277 (line in Coconut source)
    return True  #278 (line in Coconut source)


# Sheets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row)  #274 (line in Coconut source)


def makeIndex(sheetId: int) -> SheetIndex:  #284 (line in Coconut source)
    """
    makeIndex :: Int -> SheetIndex
    -- from a sheet's sheetId, which is in its SheetInfo
    """  #288 (line in Coconut source)
    return SheetIndex(sheetId)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeIndex)  #284 (line in Coconut source)


def getSheetIdentifier(info: SheetInfo) -> SheetIdentifier:  #292 (line in Coconut source)
    """
    getSheetIdentifier :: SheetInfo -> SheetIdentifier
    """  #295 (line in Coconut source)
    return SheetIdentifier(info.relId, info.sheetId)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSheetIdentifier)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _find_sheet(matches: _coconut.typing.Callable[[SheetInfo], bool]) -> XlsxM[Maybe[SheetIdentifier]]:  #299 (line in Coconut source)
    return _coconut_tail_call_of(getWorkbookInfo.__fmap__)(lambda info:  #300 (line in Coconut source)
        ((listToMaybe)(  #304 (line in Coconut source)
        (map)(getSheetIdentifier,  #303 (line in Coconut source)
        (filter)(matches,  #302 (line in Coconut source)
        info.sheets)))))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_sheet)  #299 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def makeIdentifierFromName(name: str) -> XlsxM[Maybe[SheetIdentifier]]:  #308 (line in Coconut source)
    """
    makeIdentifierFromName :: Text -> XlsxM (Maybe SheetIdentifier)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(_find_sheet)(lambda info: info.name.lower() == name.lower())  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeIdentifierFromName)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def makeIdentifierFromId(sheetId: int) -> XlsxM[Maybe[SheetIdentifier]]:  #315 (line in Coconut source)
    """
    makeIdentifierFromId :: Int -> XlsxM (Maybe SheetIdentifier)
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(_find_sheet)(lambda info: info.sheetId == sheetId)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeIdentifierFromId)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def makeIndexFromName(name: str) -> XlsxM[Maybe[SheetIndex]]:  #322 (line in Coconut source)
    """
    makeIndexFromName :: Text -> XlsxM (Maybe SheetIndex)
    -- (it doesn't matter which letters are capital)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(makeIdentifierFromName(name).__fmap__)(  #327 (line in Coconut source)
        _coconut.operator.methodcaller("__fmap__", lambda identifier: SheetIndex(identifier.sheetId)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeIndexFromName)  #322 (line in Coconut source)


__all__ = [  #332 (line in Coconut source)
    "Row",  #333 (line in Coconut source)
    "SheetItem",  #334 (line in Coconut source)
    "SheetIndex",  #335 (line in Coconut source)
    "SheetIdentifier",  #336 (line in Coconut source)
    "SheetInfo",  #337 (line in Coconut source)
    "WorkbookInfo",  #338 (line in Coconut source)
    "XlsxM",  #339 (line in Coconut source)
    "runXlsxM",  #340 (line in Coconut source)
    "getWorkbookInfo",  #341 (line in Coconut source)
    "getOrParseSharedStringss",  #342 (line in Coconut source)
    "readSheetIdentifier",  #343 (line in Coconut source)
    "readSheet",  #344 (line in Coconut source)
    "collectItems",  #345 (line in Coconut source)
    "countRowsInSheet",  #346 (line in Coconut source)
    "makeIndex",  #347 (line in Coconut source)
    "getSheetIdentifier",  #348 (line in Coconut source)
    "makeIdentifierFromName",  #349 (line in Coconut source)
    "makeIdentifierFromId",  #350 (line in Coconut source)
    "makeIndexFromName"]  #351 (line in Coconut source)
