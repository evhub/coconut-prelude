#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a683d44

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Codec/Xlsx/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Lens (the xlsx package): lenses for what's in a workbook.

    xlsx ^? ixSheet("People") .. ixCellXY((1, 2)) .. cellValue .. _Just
    Xlsx() |> atSheet("People") ?~ sheet
    sheet |> cellValueAt((1, 2)) ?~ CellText("Ada")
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



from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Cell  #10 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ColumnIndex  #10 (line in Coconut source)
from prelude.Codec.Xlsx.Types import RowIndex  #10 (line in Coconut source)
from prelude.Control.Lens.At import at  #11 (line in Coconut source)
from prelude.Control.Lens.At import ix  #11 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #12 (line in Coconut source)
from prelude.Control.Lens.Iso import non  #12 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #13 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #14 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def _optional(name: str) -> Lens:  #17 (line in Coconut source)
    """A field that's None if there isn't one, as a Maybe."""  #18 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #19 (line in Coconut source)
        lambda s: Just(x) if (x := getattr(s, name)) is not None else nothing,  #20 (line in Coconut source)
        lambda s, x: s._replace(**{name: maybe(None, ident, x)}))  #21 (line in Coconut source)


#: xlSheets :: Lens' Xlsx [(Text, Worksheet)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #17 (line in Coconut source)


xlSheets: Lens = field("sheets")  #26 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)
#: xlStyles :: Lens' Xlsx Styles
xlStyles: Lens = field("styles")  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
#: xlDefinedNames :: Lens' Xlsx DefinedNames
xlDefinedNames: Lens = field("definedNames")  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
#: xlCustomProperties :: Lens' Xlsx (Map Text Variant)
xlCustomProperties: Lens = field("customProperties")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
#: xlDateBase :: Lens' Xlsx DateBase
xlDateBase: Lens = field("dateBase")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: wsColumnsProperties :: Lens' Worksheet [ColumnsProperties]
wsColumnsProperties: Lens = field("columnsProperties")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
#: wsRowPropertiesMap :: Lens' Worksheet (Map RowIndex RowProperties)
wsRowPropertiesMap: Lens = field("rowPropertiesMap")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
#: wsCells :: Lens' Worksheet CellMap
wsCells: Lens = field("cells")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
#: wsDrawing :: Lens' Worksheet (Maybe Drawing)
wsDrawing: Lens = _optional("drawing")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
#: wsMerges :: Lens' Worksheet [Range]
wsMerges: Lens = field("merges")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
#: wsSheetViews :: Lens' Worksheet (Maybe [SheetView])
wsSheetViews: Lens = _optional("sheetViews")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
#: wsPageSetup :: Lens' Worksheet (Maybe PageSetup)
wsPageSetup: Lens = _optional("pageSetup")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
#: wsConditionalFormattings :: Lens' Worksheet (Map SqRef ConditionalFormatting)
wsConditionalFormattings: Lens = field("conditionalFormattings")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
#: wsDataValidations :: Lens' Worksheet (Map SqRef DataValidation)
wsDataValidations: Lens = field("dataValidations")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
#: wsPivotTables :: Lens' Worksheet [PivotTable]
wsPivotTables: Lens = field("pivotTables")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
#: wsAutoFilter :: Lens' Worksheet (Maybe AutoFilter)
wsAutoFilter: Lens = _optional("autoFilter")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
#: wsTables :: Lens' Worksheet [Table]
wsTables: Lens = field("tables")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
#: wsProtection :: Lens' Worksheet (Maybe SheetProtection)
wsProtection: Lens = _optional("protection")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
#: wsSharedFormulas :: Lens' Worksheet (Map SharedFormulaIndex SharedFormulaOptions)
wsSharedFormulas: Lens = field("sharedFormulas")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
#: wsState :: Lens' Worksheet SheetState
wsState: Lens = field("state")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)

#: cellStyle :: Lens' Cell (Maybe Int)
cellStyle: Lens = _optional("style")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
#: cellValue :: Lens' Cell (Maybe CellValue)
cellValue: Lens = _optional("value")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
#: cellComment :: Lens' Cell (Maybe Comment)
cellComment: Lens = _optional("comment")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
#: cellFormula :: Lens' Cell (Maybe CellFormula)
cellFormula: Lens = _optional("formula")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


# Sheets, by their names:


# (sheets are in an order, and dicts keep it)
_by_name = iso(dict, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.items()) if TYPE_CHECKING else _coconut.operator.methodcaller("items")), (list, 0, False)))  #81 (line in Coconut source)


def ixSheet(name: str) -> Traversal:  #84 (line in Coconut source)
    """
    ixSheet :: Text -> Traversal' Xlsx Worksheet
    """  #87 (line in Coconut source)
    return _coconut_forward_compose(ix(name), _by_name, xlSheets)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixSheet)  #84 (line in Coconut source)


def atSheet(name: str) -> Lens:  #91 (line in Coconut source)
    """
    atSheet :: Text -> Lens' Xlsx (Maybe Worksheet)
    -- a new sheet goes after the others
    """  #95 (line in Coconut source)
    return _coconut_forward_compose(at(name), _by_name, xlSheets)  #96 (line in Coconut source)


# Cells, by their places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atSheet)  #91 (line in Coconut source)


def ixCellRC(place: (_coconut.typing.Tuple[RowIndex, ColumnIndex])) -> Traversal:  #102 (line in Coconut source)
    """
    ixCellRC :: (RowIndex, ColumnIndex) -> Traversal' Worksheet Cell
    """  #105 (line in Coconut source)
    return _coconut_forward_compose(ix(place), wsCells)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixCellRC)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def ixCellXY(place: (_coconut.typing.Tuple[ColumnIndex, RowIndex])) -> Traversal:  #109 (line in Coconut source)
    """
    ixCellXY :: (ColumnIndex, RowIndex) -> Traversal' Worksheet Cell
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(ixCellRC)((place[1], place[0]))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixCellXY)  #109 (line in Coconut source)


def atCellRC(place: (_coconut.typing.Tuple[RowIndex, ColumnIndex])) -> Lens:  #116 (line in Coconut source)
    """
    atCellRC :: (RowIndex, ColumnIndex) -> Lens' Worksheet (Maybe Cell)
    """  #119 (line in Coconut source)
    return _coconut_forward_compose(at(place), wsCells)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atCellRC)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def atCellXY(place: (_coconut.typing.Tuple[ColumnIndex, RowIndex])) -> Lens:  #123 (line in Coconut source)
    """
    atCellXY :: (ColumnIndex, RowIndex) -> Lens' Worksheet (Maybe Cell)
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(atCellRC)((place[1], place[0]))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atCellXY)  #123 (line in Coconut source)


def cellValueAtRC(place: (_coconut.typing.Tuple[RowIndex, ColumnIndex])) -> Lens:  #130 (line in Coconut source)
    """
    cellValueAtRC :: (RowIndex, ColumnIndex) -> Lens' Worksheet (Maybe CellValue)
    """  #133 (line in Coconut source)
    return _coconut_forward_compose(cellValue, non(Cell()), atCellRC(place))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cellValueAtRC)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def cellValueAtXY(place: (_coconut.typing.Tuple[ColumnIndex, RowIndex])) -> Lens:  #137 (line in Coconut source)
    """
    cellValueAtXY :: (ColumnIndex, RowIndex) -> Lens' Worksheet (Maybe CellValue)
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(cellValueAtRC)((place[1], place[0]))  #141 (line in Coconut source)


#: ixCell :: (RowIndex, ColumnIndex) -> Traversal' Worksheet Cell
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cellValueAtXY)  #137 (line in Coconut source)


ixCell = ixCellRC  #145 (line in Coconut source)
#: atCell :: (RowIndex, ColumnIndex) -> Lens' Worksheet (Maybe Cell)
atCell = atCellRC  #147 (line in Coconut source)
#: cellValueAt :: (RowIndex, ColumnIndex) -> Lens' Worksheet (Maybe CellValue)
cellValueAt = cellValueAtRC  #149 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "xlSheets",  #153 (line in Coconut source)
    "xlStyles",  #154 (line in Coconut source)
    "xlDefinedNames",  #155 (line in Coconut source)
    "xlCustomProperties",  #156 (line in Coconut source)
    "xlDateBase",  #157 (line in Coconut source)
    "wsColumnsProperties",  #158 (line in Coconut source)
    "wsRowPropertiesMap",  #159 (line in Coconut source)
    "wsCells",  #160 (line in Coconut source)
    "wsDrawing",  #161 (line in Coconut source)
    "wsMerges",  #162 (line in Coconut source)
    "wsSheetViews",  #163 (line in Coconut source)
    "wsPageSetup",  #164 (line in Coconut source)
    "wsConditionalFormattings",  #165 (line in Coconut source)
    "wsDataValidations",  #166 (line in Coconut source)
    "wsPivotTables",  #167 (line in Coconut source)
    "wsAutoFilter",  #168 (line in Coconut source)
    "wsTables",  #169 (line in Coconut source)
    "wsProtection",  #170 (line in Coconut source)
    "wsSharedFormulas",  #171 (line in Coconut source)
    "wsState",  #172 (line in Coconut source)
    "cellStyle",  #173 (line in Coconut source)
    "cellValue",  #174 (line in Coconut source)
    "cellComment",  #175 (line in Coconut source)
    "cellFormula",  #176 (line in Coconut source)
    "ixSheet",  #177 (line in Coconut source)
    "atSheet",  #178 (line in Coconut source)
    "ixCellRC",  #179 (line in Coconut source)
    "ixCellXY",  #180 (line in Coconut source)
    "atCellRC",  #181 (line in Coconut source)
    "atCellXY",  #182 (line in Coconut source)
    "cellValueAtRC",  #183 (line in Coconut source)
    "cellValueAtXY",  #184 (line in Coconut source)
    "ixCell",  #185 (line in Coconut source)
    "atCell",  #186 (line in Coconut source)
    "cellValueAt"]  #187 (line in Coconut source)
