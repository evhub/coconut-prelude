#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9864a088

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Parser/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Parser (the xlsx package): a workbook from a file.

    match toXlsxEither(contents):
        case Right(xlsx): ...
        case Left(MissingFile(path)): ...

Anything in the file that the types have no place for, such as the shapes in a
drawing, is left out.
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



import posixpath as _posixpath  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
from xml.etree import ElementTree as _ET  #14 (line in Coconut source)

from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
import prelude.Codec.Archive.Zip as _Zip  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.PivotTable import Cache  #18 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.PivotTable import cache_from  #18 (line in Coconut source)
from prelude.Codec.Xlsx.Parser.PivotTable import pivot_table_from  #18 (line in Coconut source)
from prelude.Codec.Xlsx.Types import AutoFilter  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import AutomaticHeight  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Cell  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellBool  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellDouble  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellError  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellFormula  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellRich  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellText  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellValue  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CfRule  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ColumnsProperties  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Comment  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CustomHeight  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import DataValidation  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import DateBase1900  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import DateBase1904  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Drawing  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ErrorType  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import FileInfo  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import NormalFormula  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import PageSetup  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Picture  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import RichTextRun  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import RowProperties  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SharedFormula  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SharedFormulaOptions  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SheetProtection  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SheetState  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SheetView  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Table  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Worksheet  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Xlsx  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import chartSpaceFromElement  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import drawingFromElement  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import fromSingleCellRef  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import singleCellRef  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types import variantFromElement  #19 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Invalid  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import child  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import children  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import from_text  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element_or  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import maybe_in_element  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import relation_type  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import text_in  #59 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import understood  #59 (line in Coconut source)


class ParseError(Exception):  #74 (line in Coconut source)
    """
    data ParseError
    -- why a file isn't a workbook
    """  #78 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #80 (line in Coconut source)
        return type(self) is type(other) and self.args == T.cast(ParseError, other).args  #81 (line in Coconut source)


    def __hash__(self) -> int:  #83 (line in Coconut source)
        return hash((type(self), self.args))  #83 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #83 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #83 (line in Coconut source)

class InvalidZipArchive(ParseError):  #86 (line in Coconut source)
    """InvalidZipArchive :: String -> ParseError"""  #87 (line in Coconut source)


class MissingFile(ParseError):  #90 (line in Coconut source)
    """MissingFile :: FilePath -> ParseError"""  #91 (line in Coconut source)


class InvalidFile(ParseError):  #94 (line in Coconut source)
    """InvalidFile :: FilePath -> Text -> ParseError"""  #95 (line in Coconut source)


class InvalidRef(ParseError):  #98 (line in Coconut source)
    """
    InvalidRef :: FilePath -> RefId -> ParseError
    -- a file has an id for another one that isn't there
    """  #102 (line in Coconut source)


class InconsistentXlsx(ParseError):  #105 (line in Coconut source)
    """InconsistentXlsx :: Text -> ParseError"""  #106 (line in Coconut source)


# Files:


@_coconut_tco  #112 (line in Coconut source)
def _entry(archive: _Zip.Archive, path: str) -> _coconut.typing.Optional[bytes]:  #112 (line in Coconut source)
    _coconut_case_match_to_0 = _Zip.findEntryByPath(path, archive)  #113 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #114 (line in Coconut source)
        entry = _coconut.unmatched  #114 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #114 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #114 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_0[0]  #114 (line in Coconut source)
            _coconut_case_match_check_0 = True  #114 (line in Coconut source)
    if _coconut_case_match_check_0:  #114 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
        return _coconut_tail_call_of(_Zip.fromEntry)(entry)  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        return None  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #112 (line in Coconut source)


def _contents(archive: _Zip.Archive, path: str) -> bytes:  #120 (line in Coconut source)
    found = _entry(archive, path)  #121 (line in Coconut source)
    if found is None:  #122 (line in Coconut source)
        raise MissingFile(path)  #123 (line in Coconut source)
    return found  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #120 (line in Coconut source)


def _parsed(path: str, contents: bytes) -> Element:  #127 (line in Coconut source)
    try:  #128 (line in Coconut source)
        return _ET.fromstring(contents)  #129 (line in Coconut source)
    except _ET.ParseError as err:  #130 (line in Coconut source)
        raise InvalidFile(path, str(err)) from err  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _root(archive: _Zip.Archive, path: str) -> Element:  #134 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(  #134 (line in Coconut source)
        path, _contents(archive, path))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #134 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _maybe_root(archive: _Zip.Archive, path: str) -> _coconut.typing.Optional[Element]:  #139 (line in Coconut source)
    _coconut_where_found_0 = _entry(archive, path)  #141 (line in Coconut source)


    if _coconut_where_found_0 is None:  #140 (line in Coconut source)
        return None  #140 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(path, _coconut_where_found_0)  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_root)  #139 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #144 (line in Coconut source)

def _reading(path: str, read: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #144 (line in Coconut source)
    """What's read from a file, for an error that says which one it was."""  #145 (line in Coconut source)
    try:  #146 (line in Coconut source)
        return read()  #147 (line in Coconut source)
    except Invalid as err:  #148 (line in Coconut source)
        raise InvalidFile(path, str(err)) from err  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #144 (line in Coconut source)


class Relations(_coconut.NamedTuple("Relations", [("path", 'str'), ("files", 'T.Mapping[str, (_coconut.typing.Tuple[str, str])]')])):  #152 (line in Coconut source)
    """The ids of the files that the one at a path needs: what they are, and where."""  #153 (line in Coconut source)

    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('path', 'files')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        path: str  #152 (line in Coconut source)
        files: T.Mapping[str, (_coconut.typing.Tuple[str, str])]  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, files,) = _coconut.data_field_getters(2)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

    def at(self, i: str) -> str:  #155 (line in Coconut source)
        if i not in self.files:  #156 (line in Coconut source)
            raise InvalidRef(self.path, i)  #157 (line in Coconut source)
        return self.files[i][1]  #158 (line in Coconut source)


    def of_type(self, name: str) -> T.List[str]:  #160 (line in Coconut source)
        return [target for kind, target in self.files.values() if kind == relation_type(name)]  #161 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'files'))  #161 (line in Coconut source)

def relations_from(path: str, root: _coconut.typing.Optional[Element]) -> Relations:  #164 (line in Coconut source)
    return Relations(path, frozendict({} if root is None else {  #165 (line in Coconut source)
        in_element(el, "Id", str): (  #166 (line in Coconut source)
            in_element(el, "Type", str),  #167 (line in Coconut source)
            _posixpath.normpath(  #168 (line in Coconut source)
                _posixpath.join(  #169 (line in Coconut source)
                    "/", _posixpath.dirname(path), in_element(el, "Target", str))  #170 (line in Coconut source)
            ).lstrip("/"))  #172 (line in Coconut source)
        for el in children(root, "rel:Relationship")}))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relations_from)  #164 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def relations_path(path: str) -> str:  #178 (line in Coconut source)
    _coconut_where_folder_0, _coconut_where_name_0 = _posixpath.split(path)  #180 (line in Coconut source)


    return _coconut_tail_call_of(_posixpath.join)(_coconut_where_folder_0, "_rels", _coconut_where_name_0 + ".rels")  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(relations_path)  #178 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _relations(archive: _Zip.Archive, path: str) -> Relations:  #183 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(  #184 (line in Coconut source)
        path, lambda: relations_from(path, _maybe_root(archive, relations_path(path))))  #185 (line in Coconut source)


# Cells:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relations)  #183 (line in Coconut source)


def rich_or_plain(element: Element) -> _coconut.typing.Union[str, T.List[RichTextRun]]:  #192 (line in Coconut source)
    """The text of a shared string, a cell, or a comment."""  #193 (line in Coconut source)
    _coconut_where_runs_0 = children(element, "r")  #197 (line in Coconut source)


    return [RichTextRun.__fromXML__(run) for run in _coconut_where_runs_0] if _coconut_where_runs_0 else (  #194 (line in Coconut source)
        "".join(map(text_in, children(element, "t"))))  #195 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rich_or_plain)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def text_value(text: _coconut.typing.Union[str, T.List[RichTextRun]]) -> CellValue:  #200 (line in Coconut source)
    if (_coconut.isinstance)(text, str):  #201 (line in Coconut source)
        return _coconut_tail_call_of(CellText)(text)  #201 (line in Coconut source)
    return _coconut_tail_call_of(CellRich)(text)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(text_value)  #200 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _value(shared: _coconut.typing.Sequence[CellValue], cell: Element) -> _coconut.typing.Optional[CellValue]:  #204 (line in Coconut source)
    """What's in a cell."""  #205 (line in Coconut source)
    kind = cell.get("t", "n")  #206 (line in Coconut source)
    if kind == "inlineStr":  #207 (line in Coconut source)
        inside = child(cell, "is")  #208 (line in Coconut source)
        if inside is None:  #209 (line in Coconut source)
            return None  #209 (line in Coconut source)
        return _coconut_tail_call_of(text_value)(rich_or_plain(inside))  #209 (line in Coconut source)
    element = child(cell, "v")  #210 (line in Coconut source)
    if element is None:  #211 (line in Coconut source)
        return None  #212 (line in Coconut source)
    text = text_in(element)  #213 (line in Coconut source)
    _coconut_case_match_to_1 = kind  #214 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #215 (line in Coconut source)
    _coconut_case_match_check_1 = True  #215 (line in Coconut source)
    if _coconut_case_match_check_1:  #215 (line in Coconut source)
        _coconut_case_match_check_1 = False  #215 (line in Coconut source)
        if not _coconut_case_match_check_1:  #215 (line in Coconut source)
            if _coconut_case_match_to_1 == "str":  #215 (line in Coconut source)
                _coconut_case_match_check_1 = True  #215 (line in Coconut source)

        if not _coconut_case_match_check_1:  #215 (line in Coconut source)
            if _coconut_case_match_to_1 == "d":  #215 (line in Coconut source)
                _coconut_case_match_check_1 = True  #215 (line in Coconut source)

    if _coconut_case_match_check_1 is True:  #215 (line in Coconut source)
        return _coconut_tail_call_of(CellText)(text)  #216 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #217 (line in Coconut source)
        if _coconut_case_match_to_1 == "s":  #217 (line in Coconut source)
            _coconut_case_match_check_1 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #217 (line in Coconut source)
            i = from_text(int, text)  #218 (line in Coconut source)
            if not 0 <= i < len(shared):  #219 (line in Coconut source)
                raise Invalid(f"bad shared string index {i}")  #220 (line in Coconut source)
            return shared[i]  #221 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #222 (line in Coconut source)
        if _coconut_case_match_to_1 == "n":  #222 (line in Coconut source)
            _coconut_case_match_check_1 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #222 (line in Coconut source)
            if text.strip():  #223 (line in Coconut source)
                return _coconut_tail_call_of(CellDouble)(from_text(float, text))  #223 (line in Coconut source)
            return None  #223 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #224 (line in Coconut source)
        if _coconut_case_match_to_1 == "b":  #224 (line in Coconut source)
            _coconut_case_match_check_1 = True  #224 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #224 (line in Coconut source)
            return _coconut_tail_call_of(CellBool)(from_text(bool, text))  #225 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #226 (line in Coconut source)
        if _coconut_case_match_to_1 == "e":  #226 (line in Coconut source)
            _coconut_case_match_check_1 = True  #226 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #226 (line in Coconut source)
            return _coconut_tail_call_of(CellError)(from_text(ErrorType, text))  #227 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            assert kind not in ("str", "d", "s", "n", "b", "e")  #228 (line in Coconut source)
        raise Invalid(f"unexpected cell type {kind}")  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #204 (line in Coconut source)


def _formula(element: Element) -> (_coconut.typing.Tuple[_coconut.typing.Optional[CellFormula], T.Dict[int, SharedFormulaOptions]]):  #232 (line in Coconut source)
    """A cell's formula, and the whole of a shared one if it's there."""  #233 (line in Coconut source)
    kind = element.get("t", "normal")  #234 (line in Coconut source)
    text = element.text or ""  #235 (line in Coconut source)
    names = in_element_or(element, "bx", bool, False)  #236 (line in Coconut source)
    calculate = in_element_or(element, "ca", bool, False)  #237 (line in Coconut source)
    if kind != "shared":  #238 (line in Coconut source)
        # (an array's formula is the same in its first cell, and a table's isn't a formula)
        return CellFormula(NormalFormula(text), names, calculate) if text else None, {}  #240 (line in Coconut source)
    i = in_element(element, "si", int)  #241 (line in Coconut source)
    ref = element.get("ref")  #242 (line in Coconut source)
    return CellFormula(SharedFormula(i), names, calculate), (  #243 (line in Coconut source)
        {} if ref is None else {i: SharedFormulaOptions(ref, text)})  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_formula)  #232 (line in Coconut source)


def _place(ref: _coconut.typing.Optional[str], before: (_coconut.typing.Tuple[int, int])) -> (_coconut.typing.Tuple[int, int]):  #248 (line in Coconut source)
    """A cell's place, which is the next one if it doesn't say so."""  #249 (line in Coconut source)
    if ref is None:  #250 (line in Coconut source)
        return before[0], before[1] + 1  #251 (line in Coconut source)
    _coconut_case_match_to_2 = fromSingleCellRef(ref)  #252 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #253 (line in Coconut source)
    if TYPE_CHECKING:  #253 (line in Coconut source)
        _coconut_match_set_name_place = _coconut.unmatched  #253 (line in Coconut source)
        place = _coconut.unmatched  #253 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #253 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #253 (line in Coconut source)
            _coconut_match_set_name_place = _coconut_match_temp_1[0]  #253 (line in Coconut source)
            _coconut_case_match_check_2 = True  #253 (line in Coconut source)
    if _coconut_case_match_check_2:  #253 (line in Coconut source)
        place = _coconut_match_set_name_place  #253 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #253 (line in Coconut source)
        return place  #254 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #255 (line in Coconut source)
        raise Invalid(f"bad cell reference {ref}")  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #248 (line in Coconut source)


class ReadCell(_coconut.NamedTuple("ReadCell", [("place", '(_coconut.typing.Tuple[int, int])'), ("cell", 'Cell'), ("shared", 'T.Mapping[int, SharedFormulaOptions]')])):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('place', 'cell', 'shared')  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        place: (_coconut.typing.Tuple[int, int])  #259 (line in Coconut source)
        cell: Cell  #259 (line in Coconut source)
        shared: T.Mapping[int, SharedFormulaOptions]  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, cell, shared,) = _coconut.data_field_getters(3)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'cell', 'shared'))  #259 (line in Coconut source)


def row_from(  #266 (line in Coconut source)
    shared: _coconut.typing.Sequence[CellValue],  #267 (line in Coconut source)
    before: int,  #268 (line in Coconut source)
    row: Element) -> (  #269 (line in Coconut source)
    _coconut.typing.Tuple[int, RowProperties, T.List[ReadCell]]):  #270 (line in Coconut source)
    """A row's number (the next one, if it doesn't say so), and what's in it."""  #271 (line in Coconut source)
    number = in_element_or(row, "r", int, before + 1)  #272 (line in Coconut source)
    height = maybe_in_element(row, "ht", float)  #273 (line in Coconut source)
    is_custom = in_element_or(row, "customHeight", bool, False)  #274 (line in Coconut source)

    def read(last: _coconut.typing.Optional[ReadCell], element: Element) -> ReadCell:  #276 (line in Coconut source)
        formula = child(element, "f")  #277 (line in Coconut source)
        known, options = (None, {}) if formula is None else _formula(formula)  #278 (line in Coconut source)
        return ReadCell(  #279 (line in Coconut source)
            _place(element.get("r"), (number, 0) if last is None else last.place),  #280 (line in Coconut source)
            Cell(  #281 (line in Coconut source)
                maybe_in_element(element, "s", int),  #282 (line in Coconut source)
                _value(shared, element),  #283 (line in Coconut source)
                None,  #284 (line in Coconut source)
                known),  #285 (line in Coconut source)
            options)  #287 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"_coconut": lambda: _coconut, "ReadCell": lambda: ReadCell, "Element": lambda: Element})  #276 (line in Coconut source)


    return (  #290 (line in Coconut source)
        number,  #291 (line in Coconut source)
        RowProperties((  #292 (line in Coconut source)
                None if height is None  #294 (line in Coconut source)
                else CustomHeight(height) if is_custom  #295 (line in Coconut source)
                else AutomaticHeight(height)),  #296 (line in Coconut source)
            maybe_in_element(row, "s", int),  #298 (line in Coconut source)
            in_element_or(row, "hidden", bool, False)), [  #299 (line in Coconut source)
            cell for cell in scan(read, children(row, "c"), None) if cell is not None])  #302 (line in Coconut source)


# Comments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row_from)  #266 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _hidden_comments(shapes: Element) -> T.List[str]:  #310 (line in Coconut source)
    """The places of comments whose boxes aren't shown."""  #311 (line in Coconut source)

    @_coconut_tco  #313 (line in Coconut source)
    def place(shape: Element) -> str:  #313 (line in Coconut source)
        row, column = [  #314 (line in Coconut source)
            next(iter(children(shape, "x:ClientData", name)), None)  #315 (line in Coconut source)
            for name in ("x:Row", "x:Column")]  #316 (line in Coconut source)
        return _coconut_tail_call_of(singleCellRef)((_number(row) + 1, _number(column) + 1))  #318 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(place, None, lambda: {"Element": lambda: Element, "str": lambda: str})  #313 (line in Coconut source)


    return _coconut_tail_call_of(understood)(place, [  #320 (line in Coconut source)
        shape for shape in children(shapes, "v:shape")  #321 (line in Coconut source)
        if "visibility:hidden" in shape.get("style", "").replace(" ", "").split(";")])  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hidden_comments)  #310 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def _number(element: _coconut.typing.Optional[Element]) -> int:  #326 (line in Coconut source)
    return _coconut_tail_call_of(from_text)(int, (None if element is None else element.text) or "0")  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #326 (line in Coconut source)


def _comments(comments: Element, shapes: _coconut.typing.Optional[Element]) -> T.Dict[(_coconut.typing.Tuple[int, int]), Comment]:  #329 (line in Coconut source)
    authors = [text_in(author) for author in children(comments, "authors", "author")]  #330 (line in Coconut source)
    hidden = [] if shapes is None else _hidden_comments(shapes)  #331 (line in Coconut source)

    def read(element: Element) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), Comment]):  #333 (line in Coconut source)
        ref = in_element(element, "ref", str)  #334 (line in Coconut source)
        author = in_element_or(element, "authorId", int, -1)  #335 (line in Coconut source)
        inside = child(element, "text")  #336 (line in Coconut source)
        return _place(ref, (0, 0)), Comment(  #337 (line in Coconut source)
            "" if inside is None else rich_or_plain(inside),  #338 (line in Coconut source)
            authors[author] if 0 <= author < len(authors) else "", (  #339 (line in Coconut source)
                ref not in hidden  #341 (line in Coconut source)
                and element.get("visible", "true").lower() not in ("0", "false")))  #342 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"Element": lambda: Element, "_coconut": lambda: _coconut, "int": lambda: int, "Comment": lambda: Comment})  #333 (line in Coconut source)


    return dict([read(el) for el in children(comments, "commentList", "comment")])  #346 (line in Coconut source)


# Drawings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comments)  #329 (line in Coconut source)


def _content_type(types: Element, path: str) -> str:  #352 (line in Coconut source)
    found = [  #353 (line in Coconut source)
        in_element(el, "ContentType", str)  #354 (line in Coconut source)
        for el in children(types, "ct:Override")  #355 (line in Coconut source)
        if el.get("PartName", "").lstrip("/").lower() == path.lower()  #356 (line in Coconut source)
        ] + [  #357 (line in Coconut source)
        in_element(el, "ContentType", str)  #358 (line in Coconut source)
        for el in children(types, "ct:Default")  #359 (line in Coconut source)
        if path.lower().endswith("." + el.get("Extension", "").lower())]  #360 (line in Coconut source)
    if not found:  #362 (line in Coconut source)
        raise InvalidFile(path, "Missing content type")  #363 (line in Coconut source)
    return found[0]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content_type)  #352 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _drawing(archive: _Zip.Archive, types: Element, path: str) -> Drawing:  #367 (line in Coconut source)
    relations = _relations(archive, path)  #368 (line in Coconut source)

    @_coconut_tco  #370 (line in Coconut source)
    def file(ref: str) -> FileInfo:  #370 (line in Coconut source)
        _coconut_where_target_0 = relations.at(ref)  #376 (line in Coconut source)

        return _coconut_tail_call_of(FileInfo)(  #371 (line in Coconut source)
            _coconut_where_target_0[len("xl/media/"):] if _coconut_where_target_0.startswith("xl/media/") else _coconut_where_target_0,  #372 (line in Coconut source)
            _content_type(types, _coconut_where_target_0),  #373 (line in Coconut source)
            _contents(archive, _coconut_where_target_0))  #374 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(file, None, lambda: {"str": lambda: str, "FileInfo": lambda: FileInfo})  #370 (line in Coconut source)


    @_coconut_tco  #378 (line in Coconut source)
    def chart(ref: str) -> T.Any:  #378 (line in Coconut source)
        _coconut_where_target_1 = relations.at(ref)  #380 (line in Coconut source)

        return _coconut_tail_call_of(_reading)(_coconut_where_target_1, lambda: chartSpaceFromElement(_root(archive, _coconut_where_target_1)))  #379 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(chart, None, lambda: {"str": lambda: str, "T": lambda: T})  #378 (line in Coconut source)


    @_coconut_tco  #382 (line in Coconut source)
    def resolved(obj: T.Any) -> T.Any:  #382 (line in Coconut source)
        if not (isinstance)(obj, Picture):  #383 (line in Coconut source)
            return _coconut_tail_call_of(obj._replace)(chartSpace=chart(obj.chartSpace))  #383 (line in Coconut source)
        if obj.blipFill.imageInfo is None:  #384 (line in Coconut source)
            return obj  #384 (line in Coconut source)
        return _coconut_tail_call_of(obj._replace)(  #385 (line in Coconut source)
                blipFill=obj.blipFill._replace(imageInfo=file(obj.blipFill.imageInfo)))  #386 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(resolved, None, lambda: {"T": lambda: T})  #382 (line in Coconut source)


    unresolved = _reading(path, lambda: drawingFromElement(_root(archive, path)))  #390 (line in Coconut source)
    return _coconut_tail_call_of(Drawing)([  #391 (line in Coconut source)
        T.cast(T.Any, anchor)._replace(object=resolved(anchor.object))  #392 (line in Coconut source)
        for anchor in unresolved.anchors])  #393 (line in Coconut source)


# Sheets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawing)  #367 (line in Coconut source)


def _pairs(element: Element, read: _coconut.typing.Callable[[Element], T.Any]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[str, ...]), T.Any]):  #400 (line in Coconut source)
    return (in_element(element, "sqref", T.Tuple[str, ...]), read(element))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pairs)  #400 (line in Coconut source)


class _Book(_coconut.NamedTuple("_Book", [("archive", '_Zip.Archive'), ("shared", '_coconut.typing.Sequence[CellValue]'), ("types", 'Element'), ("caches", 'T.Mapping[int, Cache]')])):  #404 (line in Coconut source)
    __slots__ = ()  #404 (line in Coconut source)
    _coconut_is_data = True  #404 (line in Coconut source)
    __match_args__ = ('archive', 'shared', 'types', 'caches')  #404 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #404 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #404 (line in Coconut source)
    def __eq__(self, other):  #404 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #404 (line in Coconut source)
    def __hash__(self):  #404 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #404 (line in Coconut source)
    if not TYPE_CHECKING:  #404 (line in Coconut source)
        archive: _Zip.Archive  #404 (line in Coconut source)
        shared: _coconut.typing.Sequence[CellValue]  #404 (line in Coconut source)
        types: Element  #404 (line in Coconut source)
        caches: T.Mapping[int, Cache]  #404 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #404 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #404 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #404 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #404 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #404 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (archive, shared, types, caches,) = _coconut.data_field_getters(4)  #404 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #404 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('archive', 'shared', 'types', 'caches'))  #404 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def _sheet(book: _Book, path: str, state: SheetState) -> Worksheet:  #412 (line in Coconut source)
    root = _root(book.archive, path)  #413 (line in Coconut source)
    relations = _relations(book.archive, path)  #414 (line in Coconut source)
    rows = list(scan(  #415 (line in Coconut source)
        lambda before, row: row_from(book.shared, before[0], row),  #416 (line in Coconut source)
        children(root, "sheetData", "row"),  #417 (line in Coconut source)
        (0, RowProperties(), T.cast(T.List[ReadCell], []))))  #418 (line in Coconut source)
    comment_files = relations.of_type("comments")  #420 (line in Coconut source)
    shapes = [  #421 (line in Coconut source)
        _maybe_root(book.archive, relations.at(in_element(el, "r:id", str)))  #422 (line in Coconut source)
        for el in children(root, "legacyDrawing")  #423 (line in Coconut source)
        ] if comment_files else []  #424 (line in Coconut source)
    comments = {  #425 (line in Coconut source)
        place: comment  #426 (line in Coconut source)
        for file in comment_files  #427 (line in Coconut source)
        for found in (_maybe_root(book.archive, file),) if found is not None  #428 (line in Coconut source)
        for place, comment in _comments(found, shapes[0] if shapes else None).items()}  #429 (line in Coconut source)
    cells = {read.place: read.cell for _, _, inside in rows for read in inside}  #431 (line in Coconut source)

    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #433 (line in Coconut source)

    @_coconut_tco  #434 (line in Coconut source)
    def optional(name: str, read: _coconut.typing.Callable[[Element], _coconut_typevar_A_1]) -> _coconut.typing.Optional[_coconut_typevar_A_1]:  #433 (line in Coconut source)
        _coconut_where_element_0 = child(root, name)  #435 (line in Coconut source)

        if _coconut_where_element_0 is None:  #434 (line in Coconut source)
            return None  #434 (line in Coconut source)
        return _coconut_tail_call_of(read)(_coconut_where_element_0)  #434 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Element": lambda: Element, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #433 (line in Coconut source)


    return _coconut_tail_call_of(Worksheet)(  #437 (line in Coconut source)
        columnsProperties=understood(  #438 (line in Coconut source)
            ColumnsProperties.__fromXML__, children(root, "cols", "col")),  #439 (line in Coconut source)
        rowPropertiesMap=frozendict({  #441 (line in Coconut source)
            number: properties for number, properties, _ in rows  #442 (line in Coconut source)
            if properties != RowProperties()}),  #443 (line in Coconut source)
        cells=frozendict({  #445 (line in Coconut source)
            **cells, **{  #446 (line in Coconut source)
                place: cells.get(place, Cell())._replace(comment=comment)  #448 (line in Coconut source)
                for place, comment in comments.items()}}),  #449 (line in Coconut source)
        drawing=optional(  #452 (line in Coconut source)
            "drawing",  #453 (line in Coconut source)
            lambda el: _drawing(  #454 (line in Coconut source)
                book.archive, book.types, relations.at(in_element(el, "r:id", str)))),  #455 (line in Coconut source)
        merges=[  #458 (line in Coconut source)
            in_element(el, "ref", str)  #459 (line in Coconut source)
            for el in children(root, "mergeCells", "mergeCell")],  #460 (line in Coconut source)
        sheetViews=understood(  #462 (line in Coconut source)
            SheetView.__fromXML__, children(root, "sheetViews", "sheetView")  #463 (line in Coconut source)
        ) or None,  #464 (line in Coconut source)
        pageSetup=optional("pageSetup", PageSetup.__fromXML__),  #465 (line in Coconut source)
        conditionalFormattings=frozendict(understood(  #466 (line in Coconut source)
            _coconut_complex_partial(_pairs, {1: lambda el: understood(CfRule.__fromXML__, children(el, "cfRule"))}, 2, ()),  #467 (line in Coconut source)
            children(root, "conditionalFormatting"))),  #468 (line in Coconut source)
        dataValidations=frozendict(understood(  #470 (line in Coconut source)
            _coconut_complex_partial(_pairs, {1: DataValidation.__fromXML__}, 2, ()),  #471 (line in Coconut source)
            children(root, "dataValidations", "dataValidation"))),  #472 (line in Coconut source)
        pivotTables=[  #474 (line in Coconut source)
            pivot_table_from(book.caches, _root(book.archive, file))  #475 (line in Coconut source)
            for file in relations.of_type("pivotTable")],  #476 (line in Coconut source)
        autoFilter=optional("autoFilter", AutoFilter.__fromXML__),  #478 (line in Coconut source)
        tables=[  #479 (line in Coconut source)
            Table.__fromXML__(  #480 (line in Coconut source)
                _root(book.archive, relations.at(in_element(el, "r:id", str))))  #481 (line in Coconut source)
            for el in children(root, "tableParts", "tablePart")],  #483 (line in Coconut source)
        protection=optional("sheetProtection", SheetProtection.__fromXML__),  #485 (line in Coconut source)
        sharedFormulas=frozendict({  #486 (line in Coconut source)
            i: options for _, _, inside in rows for read in inside  #487 (line in Coconut source)
            for i, options in read.shared.items()}),  #488 (line in Coconut source)
        state=state)  #490 (line in Coconut source)


# Everything:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sheet)  #412 (line in Coconut source)


_WORKBOOK = "xl/workbook.xml"  #497 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def _cache(archive: _Zip.Archive, path: str) -> Cache:  #500 (line in Coconut source)
    root = _root(archive, path)  #501 (line in Coconut source)
    records = maybe_in_element(root, "r:id", str)  #502 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(path, lambda: cache_from(  #503 (line in Coconut source)
        root,  #504 (line in Coconut source)
        None if records is None else _root(  #505 (line in Coconut source)
            archive, _relations(archive, path).at(records))))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cache)  #500 (line in Coconut source)


def shared_strings_from(root: _coconut.typing.Optional[Element]) -> T.List[CellValue]:  #511 (line in Coconut source)
    return [] if root is None else [  #512 (line in Coconut source)
        text_value(rich_or_plain(el)) for el in children(root, "si")]  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shared_strings_from)  #511 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _workbook(archive: _Zip.Archive) -> Xlsx:  #517 (line in Coconut source)
    root = _root(archive, _WORKBOOK)  #518 (line in Coconut source)
    relations = _relations(archive, _WORKBOOK)  #519 (line in Coconut source)
    custom = _maybe_root(archive, "docProps/custom.xml")  #520 (line in Coconut source)
    book = _Book(  #521 (line in Coconut source)
        archive,  #522 (line in Coconut source)
        _reading(  #523 (line in Coconut source)
            "xl/sharedStrings.xml",  #524 (line in Coconut source)
            lambda: shared_strings_from(_maybe_root(archive, "xl/sharedStrings.xml"))),  #525 (line in Coconut source)
        _root(archive, "[Content_Types].xml"),  #527 (line in Coconut source)
        frozendict({  #528 (line in Coconut source)
            in_element(el, "cacheId", int): (  #529 (line in Coconut source)
                _cache(archive, relations.at(in_element(el, "r:id", str))))  #530 (line in Coconut source)
            for el in children(root, "pivotCaches", "pivotCache")}))  #532 (line in Coconut source)

    def sheet(element: Element) -> (_coconut.typing.Tuple[str, Worksheet]):  #536 (line in Coconut source)
        path = relations.at(in_element(element, "r:id", str))  #537 (line in Coconut source)
        state: SheetState = in_element_or(element, "state", SheetState, "visible")  #538 (line in Coconut source)
        return (  #539 (line in Coconut source)
            in_element(element, "name", str),  #540 (line in Coconut source)
            _reading(path, lambda: _sheet(book, path, state)))  #541 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sheet, None, lambda: {"Element": lambda: Element, "_coconut": lambda: _coconut, "str": lambda: str, "Worksheet": lambda: Worksheet})  #536 (line in Coconut source)


    return _coconut_tail_call_of(Xlsx)(  #544 (line in Coconut source)
        [sheet(el) for el in children(root, "sheets", "sheet")],  #545 (line in Coconut source)
        (b"" if (__coconut_none_coalesce_0__ := _entry(archive, "xl/styles.xml")) is None else __coconut_none_coalesce_0__), [  #546 (line in Coconut source)
            (in_element(el, "name", str), el.get("localSheetId"), el.text or "")  #548 (line in Coconut source)
            for el in children(root, "definedNames", "definedName")],  #549 (line in Coconut source)
        frozendict({} if custom is None else dict(understood(  #551 (line in Coconut source)
            lambda el: (in_element(el, "name", str), variantFromElement(el[0])),  #552 (line in Coconut source)
            [el for el in children(custom, "custom:property") if len(el)]))), (  #553 (line in Coconut source)
            DateBase1904()  #556 (line in Coconut source)
            if any(  #557 (line in Coconut source)
                (in_element_or(el, "date1904", bool, False)  #558 (line in Coconut source)
                for el in children(root, "workbookPr")))  #559 (line in Coconut source)
            else DateBase1900()))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_workbook)  #517 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def toXlsxEither(contents: bytes) -> Either[ParseError, Xlsx]:  #566 (line in Coconut source)
    """
    toXlsxEither :: ByteString -> Either ParseError Xlsx
    """  #569 (line in Coconut source)
    _coconut_case_match_to_3 = _Zip.toArchiveOrFail(contents)  #570 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #571 (line in Coconut source)
    if TYPE_CHECKING:  #571 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #571 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #571 (line in Coconut source)
        message = _coconut.unmatched  #571 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #571 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #571 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #571 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_2[0]  #571 (line in Coconut source)
            _coconut_case_match_check_3 = True  #571 (line in Coconut source)
    if _coconut_case_match_check_3:  #571 (line in Coconut source)
        message = _coconut_match_set_name_message  #571 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #571 (line in Coconut source)
        return _coconut_tail_call_of(Left)(InvalidZipArchive(message))  #572 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #573 (line in Coconut source)
        if TYPE_CHECKING:  #573 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #573 (line in Coconut source)
            _coconut_match_set_name_archive = _coconut.unmatched  #573 (line in Coconut source)
            archive = _coconut.unmatched  #573 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #573 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #573 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #573 (line in Coconut source)
                _coconut_match_set_name_archive = _coconut_match_temp_3[0]  #573 (line in Coconut source)
                _coconut_case_match_check_3 = True  #573 (line in Coconut source)
        if _coconut_case_match_check_3:  #573 (line in Coconut source)
            archive = _coconut_match_set_name_archive  #573 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #573 (line in Coconut source)
            try:  #574 (line in Coconut source)
                return Right(_reading(_WORKBOOK, lambda: _workbook(archive)))  #575 (line in Coconut source)
            except ParseError as err:  #576 (line in Coconut source)
                return _coconut_tail_call_of(Left)(err)  #577 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #570 (line in Coconut source)
        if TYPE_CHECKING:  #570 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #570 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #570 (line in Coconut source)
                _coconut.match_already_handled()  #570 (line in Coconut source)
            else:  #570 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #570 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #570 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXlsxEither)  #566 (line in Coconut source)


def toXlsx(contents: bytes) -> Xlsx:  #580 (line in Coconut source)
    """
    toXlsx :: ByteString -> Xlsx
    -- a ParseError if it isn't one
    """  #584 (line in Coconut source)
    _coconut_case_match_to_4 = toXlsxEither(contents)  #585 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #586 (line in Coconut source)
    if TYPE_CHECKING:  #586 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #586 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #586 (line in Coconut source)
        err = _coconut.unmatched  #586 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #586 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #586 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #586 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[0]  #586 (line in Coconut source)
            _coconut_case_match_check_4 = True  #586 (line in Coconut source)
    if _coconut_case_match_check_4:  #586 (line in Coconut source)
        err = _coconut_match_set_name_err  #586 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #586 (line in Coconut source)
        raise err  #587 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #588 (line in Coconut source)
        if TYPE_CHECKING:  #588 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #588 (line in Coconut source)
            _coconut_match_set_name_xlsx = _coconut.unmatched  #588 (line in Coconut source)
            xlsx = _coconut.unmatched  #588 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #588 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #588 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #588 (line in Coconut source)
                _coconut_match_set_name_xlsx = _coconut_match_temp_5[0]  #588 (line in Coconut source)
                _coconut_case_match_check_4 = True  #588 (line in Coconut source)
        if _coconut_case_match_check_4:  #588 (line in Coconut source)
            xlsx = _coconut_match_set_name_xlsx  #588 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #588 (line in Coconut source)
            return xlsx  #589 (line in Coconut source)


    #: toXlsxFast :: ByteString -> Xlsx
    #: -- (Haskell's other parser; here, there's only one)
    if _coconut_case_match_check_4 is False:  #585 (line in Coconut source)
        if TYPE_CHECKING:  #585 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #585 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #585 (line in Coconut source)
                _coconut.match_already_handled()  #585 (line in Coconut source)
            else:  #585 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #585 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #585 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXlsx)  #580 (line in Coconut source)


toXlsxFast = toXlsx  #594 (line in Coconut source)
#: toXlsxEitherFast :: ByteString -> Either ParseError Xlsx
toXlsxEitherFast = toXlsxEither  #596 (line in Coconut source)


__all__ = [  #599 (line in Coconut source)
    "toXlsx",  #600 (line in Coconut source)
    "toXlsxEither",  #601 (line in Coconut source)
    "toXlsxFast",  #602 (line in Coconut source)
    "toXlsxEitherFast",  #603 (line in Coconut source)
    "ParseError",  #604 (line in Coconut source)
    "InvalidZipArchive",  #605 (line in Coconut source)
    "MissingFile",  #606 (line in Coconut source)
    "InvalidFile",  #607 (line in Coconut source)
    "InvalidRef",  #608 (line in Coconut source)
    "InconsistentXlsx"]  #609 (line in Coconut source)
