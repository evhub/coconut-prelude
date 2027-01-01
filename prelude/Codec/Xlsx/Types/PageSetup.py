#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x346c28f4

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/PageSetup.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.PageSetup (the xlsx package): how a sheet is printed.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Codec.Xlsx.Types.Internal import Codes  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Part  #7 (line in Coconut source)

if TYPE_CHECKING:  #9 (line in Coconut source)
    CellComments = _coconut.TypeAliasType("CellComments", 'T.Literal["asDisplayed", "atEnd", "none"]')  # type: _coconut.typing.TypeAlias  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    CellComments = _coconut_type_alias('CellComments', 'T.Literal["asDisplayed", "atEnd", "none"]', _coconut.globals())  #9 (line in Coconut source)

if TYPE_CHECKING:  #10 (line in Coconut source)
    PrintErrors = _coconut.TypeAliasType("PrintErrors", 'T.Literal["blank", "dash", "displayed", "NA"]')  # type: _coconut.typing.TypeAlias  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    PrintErrors = _coconut_type_alias('PrintErrors', 'T.Literal["blank", "dash", "displayed", "NA"]', _coconut.globals())  #10 (line in Coconut source)

if TYPE_CHECKING:  #11 (line in Coconut source)
    Orientation = _coconut.TypeAliasType("Orientation", 'T.Literal["default", "landscape", "portrait"]')  # type: _coconut.typing.TypeAlias  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    Orientation = _coconut_type_alias('Orientation', 'T.Literal["default", "landscape", "portrait"]', _coconut.globals())  #11 (line in Coconut source)

if TYPE_CHECKING:  #12 (line in Coconut source)
    PageOrder = _coconut.TypeAliasType("PageOrder", 'T.Literal["downThenOver", "overThenDown"]')  # type: _coconut.typing.TypeAlias  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    PageOrder = _coconut_type_alias('PageOrder', 'T.Literal["downThenOver", "overThenDown"]', _coconut.globals())  #12 (line in Coconut source)

#: data PaperSize = PaperA2 | PaperA3 | ...
if TYPE_CHECKING:  #14 (line in Coconut source)
    PaperSize = _coconut.TypeAliasType("PaperSize", 'T.Annotated[T.Literal["letter", "letterSmall", "tabloid", "ledger", "legal", "statement", "executive", "A3", "A4", "A4Small", "A5", "B4", "B5", "folio", "quarto", "standard10_14", "standard11_17", "note", "envelope9", "envelope10", "envelope11", "envelope12", "envelope14", "C", "D", "E", "envelopeDL", "envelopeC5", "envelopeC3", "envelopeC4", "envelopeC6", "envelopeC65", "envelopeB4", "envelopeB5", "envelopeB6", "envelopeItaly", "envelopeMonarch", "envelope6_3_4", "fanfoldUsStandard", "fanfoldGermanStandard", "fanfoldGermanLegal", "isoB4", "japaneseDoublePostcard", "standard9_11", "standard10_11", "standard15_11", "envelopeInvite", "letterExtra", "legalExtra", "tabloidExtra", "A4Extra", "letterTransverse", "A4Transverse", "letterExtraTransverse", "superA", "superB", "letterPlus", "A4Plus", "A5Transverse", "jisB5Transverse", "A3Extra", "A5Extra", "isoB5Extra", "A2", "A3Transverse", "A3ExtraTransverse",], Codes({"letter": "1", "letterSmall": "2", "tabloid": "3", "ledger": "4", "legal": "5", "statement": "6", "executive": "7", "A3": "8", "A4": "9", "A4Small": "10", "A5": "11", "B4": "12", "B5": "13", "folio": "14", "quarto": "15", "standard10_14": "16", "standard11_17": "17", "note": "18", "envelope9": "19", "envelope10": "20", "envelope11": "21", "envelope12": "22", "envelope14": "23", "C": "24", "D": "25", "E": "26", "envelopeDL": "27", "envelopeC5": "28", "envelopeC3": "29", "envelopeC4": "30", "envelopeC6": "31", "envelopeC65": "32", "envelopeB4": "33", "envelopeB5": "34", "envelopeB6": "35", "envelopeItaly": "36", "envelopeMonarch": "37", "envelope6_3_4": "38", "fanfoldUsStandard": "39", "fanfoldGermanStandard": "40", "fanfoldGermanLegal": "41", "isoB4": "42", "japaneseDoublePostcard": "43", "standard9_11": "44", "standard10_11": "45", "standard15_11": "46", "envelopeInvite": "47", "letterExtra": "50", "legalExtra": "51", "tabloidExtra": "52", "A4Extra": "53", "letterTransverse": "54", "A4Transverse": "55", "letterExtraTransverse": "56", "superA": "57", "superB": "58", "letterPlus": "59", "A4Plus": "60", "A5Transverse": "61", "jisB5Transverse": "62", "A3Extra": "63", "A5Extra": "64", "isoB5Extra": "65", "A2": "66", "A3Transverse": "67", "A3ExtraTransverse": "68"}),]')  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    PaperSize = _coconut_type_alias('PaperSize', 'T.Annotated[T.Literal["letter", "letterSmall", "tabloid", "ledger", "legal", "statement", "executive", "A3", "A4", "A4Small", "A5", "B4", "B5", "folio", "quarto", "standard10_14", "standard11_17", "note", "envelope9", "envelope10", "envelope11", "envelope12", "envelope14", "C", "D", "E", "envelopeDL", "envelopeC5", "envelopeC3", "envelopeC4", "envelopeC6", "envelopeC65", "envelopeB4", "envelopeB5", "envelopeB6", "envelopeItaly", "envelopeMonarch", "envelope6_3_4", "fanfoldUsStandard", "fanfoldGermanStandard", "fanfoldGermanLegal", "isoB4", "japaneseDoublePostcard", "standard9_11", "standard10_11", "standard15_11", "envelopeInvite", "letterExtra", "legalExtra", "tabloidExtra", "A4Extra", "letterTransverse", "A4Transverse", "letterExtraTransverse", "superA", "superB", "letterPlus", "A4Plus", "A5Transverse", "jisB5Transverse", "A3Extra", "A5Extra", "isoB5Extra", "A2", "A3Transverse", "A3ExtraTransverse",], Codes({"letter": "1", "letterSmall": "2", "tabloid": "3", "ledger": "4", "legal": "5", "statement": "6", "executive": "7", "A3": "8", "A4": "9", "A4Small": "10", "A5": "11", "B4": "12", "B5": "13", "folio": "14", "quarto": "15", "standard10_14": "16", "standard11_17": "17", "note": "18", "envelope9": "19", "envelope10": "20", "envelope11": "21", "envelope12": "22", "envelope14": "23", "C": "24", "D": "25", "E": "26", "envelopeDL": "27", "envelopeC5": "28", "envelopeC3": "29", "envelopeC4": "30", "envelopeC6": "31", "envelopeC65": "32", "envelopeB4": "33", "envelopeB5": "34", "envelopeB6": "35", "envelopeItaly": "36", "envelopeMonarch": "37", "envelope6_3_4": "38", "fanfoldUsStandard": "39", "fanfoldGermanStandard": "40", "fanfoldGermanLegal": "41", "isoB4": "42", "japaneseDoublePostcard": "43", "standard9_11": "44", "standard10_11": "45", "standard15_11": "46", "envelopeInvite": "47", "letterExtra": "50", "legalExtra": "51", "tabloidExtra": "52", "A4Extra": "53", "letterTransverse": "54", "A4Transverse": "55", "letterExtraTransverse": "56", "superA": "57", "superB": "58", "letterPlus": "59", "A4Plus": "60", "A5Transverse": "61", "jisB5Transverse": "62", "A3Extra": "63", "A5Extra": "64", "isoB5Extra": "65", "A2": "66", "A3Transverse": "67", "A3ExtraTransverse": "68"}),]', _coconut.globals())  #14 (line in Coconut source)



class PageSetup(_coconut.NamedTuple("PageSetup", [("paperSize", '_coconut.typing.Optional[PaperSize]'), ("paperHeight", '_coconut.typing.Optional[str]'), ("paperWidth", '_coconut.typing.Optional[str]'), ("scale", '_coconut.typing.Optional[int]'), ("firstPageNumber", '_coconut.typing.Optional[int]'), ("fitToWidth", '_coconut.typing.Optional[int]'), ("fitToHeight", '_coconut.typing.Optional[int]'), ("pageOrder", '_coconut.typing.Optional[PageOrder]'), ("orientation", '_coconut.typing.Optional[Orientation]'), ("usePrinterDefaults", '_coconut.typing.Optional[bool]'), ("blackAndWhite", '_coconut.typing.Optional[bool]'), ("draft", '_coconut.typing.Optional[bool]'), ("cellComments", '_coconut.typing.Optional[CellComments]'), ("useFirstPageNumber", '_coconut.typing.Optional[bool]'), ("errors", '_coconut.typing.Optional[PrintErrors]'), ("horizontalDpi", '_coconut.typing.Optional[int]'), ("verticalDpi", '_coconut.typing.Optional[int]'), ("copies", '_coconut.typing.Optional[int]'), ("id", '_coconut.typing.Optional[str]')]),  #63 (line in Coconut source)
    Part):  #83 (line in Coconut source)
    """
    data PageSetup
    -- paperHeight and paperWidth are like "297mm"
    """  #87 (line in Coconut source)


    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('paperSize', 'paperHeight', 'paperWidth', 'scale', 'firstPageNumber', 'fitToWidth', 'fitToHeight', 'pageOrder', 'orientation', 'usePrinterDefaults', 'blackAndWhite', 'draft', 'cellComments', 'useFirstPageNumber', 'errors', 'horizontalDpi', 'verticalDpi', 'copies', 'id')  #63 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        paperSize: _coconut.typing.Optional[PaperSize]  #63 (line in Coconut source)
        paperHeight: _coconut.typing.Optional[str]  #63 (line in Coconut source)
        paperWidth: _coconut.typing.Optional[str]  #63 (line in Coconut source)
        scale: _coconut.typing.Optional[int]  #63 (line in Coconut source)
        firstPageNumber: _coconut.typing.Optional[int]  #63 (line in Coconut source)
        fitToWidth: _coconut.typing.Optional[int]  #63 (line in Coconut source)
        fitToHeight: _coconut.typing.Optional[int]  #63 (line in Coconut source)
        pageOrder: _coconut.typing.Optional[PageOrder]  #63 (line in Coconut source)
        orientation: _coconut.typing.Optional[Orientation]  #63 (line in Coconut source)
        usePrinterDefaults: _coconut.typing.Optional[bool]  #63 (line in Coconut source)
        blackAndWhite: _coconut.typing.Optional[bool]  #63 (line in Coconut source)
        draft: _coconut.typing.Optional[bool]  #63 (line in Coconut source)
        cellComments: _coconut.typing.Optional[CellComments]  #63 (line in Coconut source)
        useFirstPageNumber: _coconut.typing.Optional[bool]  #63 (line in Coconut source)
        errors: _coconut.typing.Optional[PrintErrors]  #63 (line in Coconut source)
        horizontalDpi: _coconut.typing.Optional[int]  #63 (line in Coconut source)
        verticalDpi: _coconut.typing.Optional[int]  #63 (line in Coconut source)
        copies: _coconut.typing.Optional[int]  #63 (line in Coconut source)
        id: _coconut.typing.Optional[str]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paperSize, paperHeight, paperWidth, scale, firstPageNumber, fitToWidth, fitToHeight, pageOrder, orientation, usePrinterDefaults, blackAndWhite, draft, cellComments, useFirstPageNumber, errors, horizontalDpi, verticalDpi, copies, id,) = _coconut.data_field_getters(19)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #63 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #63 (line in Coconut source)
        __iter_getitem__ = None  #63 (line in Coconut source)
    def __new__(cls,  #63 (line in Coconut source)
        paperSize: _coconut.typing.Optional[PaperSize]=None,  #64 (line in Coconut source)
        paperHeight: _coconut.typing.Optional[str]=None,  #65 (line in Coconut source)
        paperWidth: _coconut.typing.Optional[str]=None,  #66 (line in Coconut source)
        scale: _coconut.typing.Optional[int]=None,  #67 (line in Coconut source)
        firstPageNumber: _coconut.typing.Optional[int]=None,  #68 (line in Coconut source)
        fitToWidth: _coconut.typing.Optional[int]=None,  #69 (line in Coconut source)
        fitToHeight: _coconut.typing.Optional[int]=None,  #70 (line in Coconut source)
        pageOrder: _coconut.typing.Optional[PageOrder]=None,  #71 (line in Coconut source)
        orientation: _coconut.typing.Optional[Orientation]=None,  #72 (line in Coconut source)
        usePrinterDefaults: _coconut.typing.Optional[bool]=None,  #73 (line in Coconut source)
        blackAndWhite: _coconut.typing.Optional[bool]=None,  #74 (line in Coconut source)
        draft: _coconut.typing.Optional[bool]=None,  #75 (line in Coconut source)
        cellComments: _coconut.typing.Optional[CellComments]=None,  #76 (line in Coconut source)
        useFirstPageNumber: _coconut.typing.Optional[bool]=None,  #77 (line in Coconut source)
        errors: _coconut.typing.Optional[PrintErrors]=None,  #78 (line in Coconut source)
        horizontalDpi: _coconut.typing.Optional[int]=None,  #79 (line in Coconut source)
        verticalDpi: _coconut.typing.Optional[int]=None,  #80 (line in Coconut source)
        copies: _coconut.typing.Optional[int]=None,  #81 (line in Coconut source)
        id: _coconut.typing.Optional[str]=None):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (paperSize, paperHeight, paperWidth, scale, firstPageNumber, fitToWidth, fitToHeight, pageOrder, orientation, usePrinterDefaults, blackAndWhite, draft, cellComments, useFirstPageNumber, errors, horizontalDpi, verticalDpi, copies, id))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18]}  #63 (line in Coconut source)
        _field_defaults = {"paperSize": __new__.__defaults__[0], "paperHeight": __new__.__defaults__[1], "paperWidth": __new__.__defaults__[2], "scale": __new__.__defaults__[3], "firstPageNumber": __new__.__defaults__[4], "fitToWidth": __new__.__defaults__[5], "fitToHeight": __new__.__defaults__[6], "pageOrder": __new__.__defaults__[7], "orientation": __new__.__defaults__[8], "usePrinterDefaults": __new__.__defaults__[9], "blackAndWhite": __new__.__defaults__[10], "draft": __new__.__defaults__[11], "cellComments": __new__.__defaults__[12], "useFirstPageNumber": __new__.__defaults__[13], "errors": __new__.__defaults__[14], "horizontalDpi": __new__.__defaults__[15], "verticalDpi": __new__.__defaults__[16], "copies": __new__.__defaults__[17], "id": __new__.__defaults__[18]}  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paperSize', 'paperHeight', 'paperWidth', 'scale', 'firstPageNumber', 'fitToWidth', 'fitToHeight', 'pageOrder', 'orientation', 'usePrinterDefaults', 'blackAndWhite', 'draft', 'cellComments', 'useFirstPageNumber', 'errors', 'horizontalDpi', 'verticalDpi', 'copies', 'id'))  #63 (line in Coconut source)

__all__ = [  #90 (line in Coconut source)
    "CellComments",  #91 (line in Coconut source)
    "PrintErrors",  #92 (line in Coconut source)
    "Orientation",  #93 (line in Coconut source)
    "PageOrder",  #94 (line in Coconut source)
    "PaperSize",  #95 (line in Coconut source)
    "PageSetup"]  #96 (line in Coconut source)
