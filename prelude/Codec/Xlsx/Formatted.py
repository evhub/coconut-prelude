#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47084fb3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Codec/Xlsx/Formatted.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Formatted (the xlsx package): cells with the formats that they
should have, from which a StyleSheet is made.

    bold = Format(font=Font(bold=True))
    formatWorkbook(
        [("Sheet1", {(1, 1): FormattedCell(Cell(value=CellText("Total")), bold, colSpan=2)})],
        minimalStyleSheet,
    )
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Alignment  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Border  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Cell  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellMap  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellRef  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellXf  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CfRule  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Condition  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ConditionalFormatting  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Dxf  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Fill  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Font  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import NumberFormat  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Protection  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Range  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SqRef  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import StdNumberFormat  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import StyleSheet  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import UserNumberFormat  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Worksheet  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Xlsx  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import firstUserNumFmtId  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import fromRange  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import idToStdNumberFormat  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import mkRange  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import renderStyleSheet  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types import stdNumberFormatId  #15 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    _Place = _coconut.TypeAliasType("_Place", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _Place = _coconut_type_alias('_Place', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #22 (line in Coconut source)



class Format(_coconut.NamedTuple("Format", [("alignment", '_coconut.typing.Optional[Alignment]'), ("border", '_coconut.typing.Optional[Border]'), ("fill", '_coconut.typing.Optional[Fill]'), ("font", '_coconut.typing.Optional[Font]'), ("numberFormat", '_coconut.typing.Optional[NumberFormat]'), ("protection", '_coconut.typing.Optional[Protection]'), ("pivotButton", '_coconut.typing.Optional[bool]'), ("quotePrefix", '_coconut.typing.Optional[bool]')])):  #25 (line in Coconut source)
    """data Format"""  #35 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('alignment', 'border', 'fill', 'font', 'numberFormat', 'protection', 'pivotButton', 'quotePrefix')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        alignment: _coconut.typing.Optional[Alignment]  #25 (line in Coconut source)
        border: _coconut.typing.Optional[Border]  #25 (line in Coconut source)
        fill: _coconut.typing.Optional[Fill]  #25 (line in Coconut source)
        font: _coconut.typing.Optional[Font]  #25 (line in Coconut source)
        numberFormat: _coconut.typing.Optional[NumberFormat]  #25 (line in Coconut source)
        protection: _coconut.typing.Optional[Protection]  #25 (line in Coconut source)
        pivotButton: _coconut.typing.Optional[bool]  #25 (line in Coconut source)
        quotePrefix: _coconut.typing.Optional[bool]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alignment, border, fill, font, numberFormat, protection, pivotButton, quotePrefix,) = _coconut.data_field_getters(8)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    def __new__(cls,  #25 (line in Coconut source)
        alignment: _coconut.typing.Optional[Alignment]=None,  #26 (line in Coconut source)
        border: _coconut.typing.Optional[Border]=None,  #27 (line in Coconut source)
        fill: _coconut.typing.Optional[Fill]=None,  #28 (line in Coconut source)
        font: _coconut.typing.Optional[Font]=None,  #29 (line in Coconut source)
        numberFormat: _coconut.typing.Optional[NumberFormat]=None,  #30 (line in Coconut source)
        protection: _coconut.typing.Optional[Protection]=None,  #31 (line in Coconut source)
        pivotButton: _coconut.typing.Optional[bool]=None,  #32 (line in Coconut source)
        quotePrefix: _coconut.typing.Optional[bool]=None):  #33 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (alignment, border, fill, font, numberFormat, protection, pivotButton, quotePrefix))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #25 (line in Coconut source)
        _field_defaults = {"alignment": __new__.__defaults__[0], "border": __new__.__defaults__[1], "fill": __new__.__defaults__[2], "font": __new__.__defaults__[3], "numberFormat": __new__.__defaults__[4], "protection": __new__.__defaults__[5], "pivotButton": __new__.__defaults__[6], "quotePrefix": __new__.__defaults__[7]}  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alignment', 'border', 'fill', 'font', 'numberFormat', 'protection', 'pivotButton', 'quotePrefix'))  #25 (line in Coconut source)

class FormattedCell(_coconut.NamedTuple("FormattedCell", [("cell", 'Cell'), ("format", 'Format'), ("colSpan", 'int'), ("rowSpan", 'int')])):  #38 (line in Coconut source)
    """
    data FormattedCell
    -- colSpan and rowSpan are how many columns and rows it takes up
    """  #47 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('cell', 'format', 'colSpan', 'rowSpan')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        cell: Cell  #38 (line in Coconut source)
        format: Format  #38 (line in Coconut source)
        colSpan: int  #38 (line in Coconut source)
        rowSpan: int  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cell, format, colSpan, rowSpan,) = _coconut.data_field_getters(4)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    def __new__(cls,  #38 (line in Coconut source)
        cell: Cell=Cell(),  #39 (line in Coconut source)
        format: Format=Format(),  #40 (line in Coconut source)
        colSpan: int=1,  #41 (line in Coconut source)
        rowSpan: int=1):  #42 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (cell, format, colSpan, rowSpan))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #38 (line in Coconut source)
        _field_defaults = {"cell": __new__.__defaults__[0], "format": __new__.__defaults__[1], "colSpan": __new__.__defaults__[2], "rowSpan": __new__.__defaults__[3]}  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cell', 'format', 'colSpan', 'rowSpan'))  #38 (line in Coconut source)

class FormattedCondFmt(_coconut.NamedTuple("FormattedCondFmt", [("condition", 'Condition'), ("dxf", 'Dxf'), ("priority", 'int'), ("stopIfTrue", '_coconut.typing.Optional[bool]')])):  #50 (line in Coconut source)
    """data FormattedCondFmt"""  #56 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('condition', 'dxf', 'priority', 'stopIfTrue')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        condition: Condition  #50 (line in Coconut source)
        dxf: Dxf  #50 (line in Coconut source)
        priority: int  #50 (line in Coconut source)
        stopIfTrue: _coconut.typing.Optional[bool]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (condition, dxf, priority, stopIfTrue,) = _coconut.data_field_getters(4)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    def __new__(cls,  #50 (line in Coconut source)
        condition: Condition,  #51 (line in Coconut source)
        dxf: Dxf,  #52 (line in Coconut source)
        priority: int=1,  #53 (line in Coconut source)
        stopIfTrue: _coconut.typing.Optional[bool]=None):  #54 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (condition, dxf, priority, stopIfTrue))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #50 (line in Coconut source)
        _field_defaults = {"priority": __new__.__defaults__[0], "stopIfTrue": __new__.__defaults__[1]}  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('condition', 'dxf', 'priority', 'stopIfTrue'))  #50 (line in Coconut source)

class Formatted(_coconut.NamedTuple("Formatted", [("cellMap", 'CellMap'), ("styleSheet", 'StyleSheet'), ("merges", '_coconut.typing.Sequence[Range]')])):  #59 (line in Coconut source)
    """data Formatted"""  #60 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('cellMap', 'styleSheet', 'merges')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        cellMap: CellMap  #59 (line in Coconut source)
        styleSheet: StyleSheet  #59 (line in Coconut source)
        merges: _coconut.typing.Sequence[Range]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cellMap, styleSheet, merges,) = _coconut.data_field_getters(3)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cellMap', 'styleSheet', 'merges'))  #59 (line in Coconut source)

class CondFormatted(_coconut.NamedTuple("CondFormatted", [("styleSheet", 'StyleSheet'), ("formattings", 'T.Mapping[SqRef, ConditionalFormatting]')])):  #63 (line in Coconut source)
    """data CondFormatted"""  #67 (line in Coconut source)


    # Making a style sheet:


    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('styleSheet', 'formattings')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        styleSheet: StyleSheet  #63 (line in Coconut source)
        formattings: T.Mapping[SqRef, ConditionalFormatting]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (styleSheet, formattings,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('styleSheet', 'formattings'))  #63 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)

def _with_others(known: _coconut.typing.Sequence[_coconut_typevar_A_0], wanted: _coconut.typing.Iterable[_coconut.typing.Optional[_coconut_typevar_A_0]]) -> T.List[_coconut_typevar_A_0]:  #73 (line in Coconut source)
    """What a style sheet has already, and after that, whatever else is needed."""  #74 (line in Coconut source)
    return [*known, *[x for x in dict.fromkeys(wanted) if x is not None and x not in known]]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_others)  #73 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #78 (line in Coconut source)

def _positions(xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.Dict[_coconut_typevar_A_1, int]:  #78 (line in Coconut source)
    """The first position of each."""  #79 (line in Coconut source)
    return {x: i for i, x in reversed(list(enumerate(xs)))}  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positions)  #78 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _border_at(border: _coconut.typing.Optional[Border], place: _Place, start: _Place, end: _Place) -> Border:  #83 (line in Coconut source)
        """The part of a merged cell's border that's in one of the cells that it's made of."""  #83 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #83 (line in Coconut source)
            if border is None:  #83 (line in Coconut source)
                pass  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_unhandled(border)  #83 (line in Coconut source)
                if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #83 (line in Coconut source)
                    if _coconut.isinstance(start, _coconut.tuple) and _coconut.len(start) == 2:  #83 (line in Coconut source)
                        if _coconut.isinstance(end, _coconut.tuple) and _coconut.len(end) == 2:  #83 (line in Coconut source)
                            pass  #83 (line in Coconut source)
                        else:  #83 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut.tuple_leftover(end, end if not _coconut.isinstance(end, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(start, start if not _coconut.isinstance(start, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #83 (line in Coconut source)
        if border is None:  #86 (line in Coconut source)
            return Border()  #86 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((place,)))  #87 (line in Coconut source)
        _coconut_case_item_0 = place  #87 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((start,)))  #87 (line in Coconut source)
        _coconut_case_item_1 = start  #87 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((end,)))  #87 (line in Coconut source)
        _coconut_case_item_2 = end  #87 (line in Coconut source)
        if _coconut.bool():  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #87 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #87 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #87 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #87 (line in Coconut source)
            row = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            column = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            top = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            left = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            bottom = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            right = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            return Border(  #87 (line in Coconut source)
                top=border.top if row == top else None,  #88 (line in Coconut source)
                bottom=border.bottom if row == bottom else None,  #89 (line in Coconut source)
                left=border.left if column == left else None,  #90 (line in Coconut source)
                right=border.right if column == right else None)  #91 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('4 border, place, start, end', {"border": '_coconut.typing.Optional[Border]', "place": '_Place', "start": '_Place', "end": '_Place', "return": 'Border'})  #83 (line in Coconut source)
    def _border_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """The part of a merged cell's border that's in one of the cells that it's made of."""  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 4:  #86 (line in Coconut source)
                if _coconut_match_args[0] is None:  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)

                return _coconut_tail_call_of(Border)()  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("border" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_border = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2]  #87 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #87 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2) and ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #87 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_0[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_match_temp_0[1]  #87 (line in Coconut source)
                    _coconut_match_set_name_top = _coconut_match_temp_1[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_1[1]  #87 (line in Coconut source)
                    _coconut_match_set_name_bottom = _coconut_match_temp_2[0]  #87 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_2[1]  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                border = _coconut_match_set_name_border  #87 (line in Coconut source)
                row = _coconut_match_set_name_row  #87 (line in Coconut source)
                column = _coconut_match_set_name_column  #87 (line in Coconut source)
                top = _coconut_match_set_name_top  #87 (line in Coconut source)
                left = _coconut_match_set_name_left  #87 (line in Coconut source)
                bottom = _coconut_match_set_name_bottom  #87 (line in Coconut source)
                right = _coconut_match_set_name_right  #87 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #87 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(border, (row, column), (top, left), (bottom, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)

                return _coconut_tail_call_of(Border)(  #87 (line in Coconut source)
                    top=border.top if row == top else None,  #88 (line in Coconut source)
                    bottom=border.bottom if row == bottom else None,  #89 (line in Coconut source)
                    left=border.left if column == left else None,  #90 (line in Coconut source)
                    right=border.right if column == right else None)  #91 (line in Coconut source)



        if _coconut_match_check_0 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _border_at', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




def _block(  #95 (line in Coconut source)
    start: _Place,  #96 (line in Coconut source)
    formatted_cell: FormattedCell  #97 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[_Place, Cell, Format])]:  #98 (line in Coconut source)
    """A cell, and the empty ones that it covers."""  #99 (line in Coconut source)
    end = (start[0] + formatted_cell.rowSpan - 1, start[1] + formatted_cell.colSpan - 1)  #100 (line in Coconut source)
    border = formatted_cell.format.border  #101 (line in Coconut source)
    return [  #102 (line in Coconut source)
        (start, formatted_cell.cell, formatted_cell.format) if place == start  #103 (line in Coconut source)
        else (place, Cell(), Format(border=_border_at(border, place, start, end)))  #104 (line in Coconut source)
        for place in cartesian_product(  #105 (line in Coconut source)
            range(start[0], end[0] + 1), range(start[1], end[1] + 1))]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block)  #95 (line in Coconut source)


def _with_formats(  #111 (line in Coconut source)
    cells: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Place, Cell, Format])],  #112 (line in Coconut source)
    sheet: StyleSheet) -> (  #113 (line in Coconut source)
    _coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[_Place, Cell])], StyleSheet]):  #114 (line in Coconut source)
    """The cells with their styles, and the sheet that those are in."""  #115 (line in Coconut source)
    formats = list(dict.fromkeys((x for _, _, x in cells)))  #116 (line in Coconut source)
    borders = _with_others(sheet.borders, [x.border for x in formats])  #117 (line in Coconut source)
    fills = _with_others(sheet.fills, [x.fill for x in formats])  #118 (line in Coconut source)
    fonts = _with_others(sheet.fonts, [x.font for x in formats])  #119 (line in Coconut source)
    codes = _with_others(  #120 (line in Coconut source)
        list(sheet.numFmts.values()), [  #121 (line in Coconut source)
            x.numberFormat.code for x in formats  #123 (line in Coconut source)
            if (isinstance)(x.numberFormat, UserNumberFormat)])  #124 (line in Coconut source)
    first = max([firstUserNumFmtId, *[i + 1 for i in sheet.numFmts]])  #127 (line in Coconut source)
    new_codes = dict(enumerate(codes[len(sheet.numFmts):], first))  #128 (line in Coconut source)
    numbers = {  #129 (line in Coconut source)
        **{code: i for i, code in new_codes.items()},  #130 (line in Coconut source)
        **{code: i for i, code in sheet.numFmts.items()}}  #131 (line in Coconut source)

    @_coconut_tco  #134 (line in Coconut source)
    def number_id(number: _coconut.typing.Optional[NumberFormat]) -> _coconut.typing.Optional[int]:  #134 (line in Coconut source)
        if number is None:  #135 (line in Coconut source)
            return None  #134 (line in Coconut source)
        if (isinstance)(number, UserNumberFormat):  #136 (line in Coconut source)
            return numbers[number.code]  #136 (line in Coconut source)
        return _coconut_tail_call_of(stdNumberFormatId)(T.cast(StdNumberFormat, number).implied)  #137 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(number_id, None, lambda: {"_coconut": lambda: _coconut, "NumberFormat": lambda: NumberFormat, "int": lambda: int})  #134 (line in Coconut source)


    def position(known: T.Dict[T.Any, int], x: T.Any) -> _coconut.typing.Optional[int]:  #140 (line in Coconut source)
        return None if x is None else known[x]  #141 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(position, None, lambda: {"T": lambda: T, "int": lambda: int, "_coconut": lambda: _coconut})  #140 (line in Coconut source)


    border_ids, fill_ids, font_ids = map(_positions, (borders, fills, fonts))  #143 (line in Coconut source)

    @_coconut_tco  #145 (line in Coconut source)
    def style(x: Format) -> CellXf:  #145 (line in Coconut source)
        return _coconut_tail_call_of(CellXf)(  #145 (line in Coconut source)
            numFmtId=number_id(x.numberFormat),  #146 (line in Coconut source)
            fontId=position(font_ids, x.font),  #147 (line in Coconut source)
            fillId=position(fill_ids, x.fill),  #148 (line in Coconut source)
            borderId=position(border_ids, x.border),  #149 (line in Coconut source)
            quotePrefix=x.quotePrefix,  #150 (line in Coconut source)
            pivotButton=x.pivotButton,  #151 (line in Coconut source)
            applyNumberFormat=_applied(x.numberFormat),  #152 (line in Coconut source)
            applyFont=_applied(x.font),  #153 (line in Coconut source)
            applyFill=_applied(x.fill),  #154 (line in Coconut source)
            applyBorder=_applied(x.border),  #155 (line in Coconut source)
            applyAlignment=_applied(x.alignment),  #156 (line in Coconut source)
            applyProtection=_applied(x.protection),  #157 (line in Coconut source)
            alignment=x.alignment,  #158 (line in Coconut source)
            protection=x.protection)  #159 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(style, None, lambda: {"Format": lambda: Format, "CellXf": lambda: CellXf})  #145 (line in Coconut source)


    styles = {x: style(x) for x in formats if x != Format()}  #162 (line in Coconut source)
    cell_styles = _with_others(sheet.cellXfs, list(styles.values()))  #163 (line in Coconut source)
    style_ids = _positions(cell_styles)  #164 (line in Coconut source)
    return ([  #165 (line in Coconut source)
            (place, cell._replace(style=(  #167 (line in Coconut source)
                style_ids[styles[x]] if x in styles else None)))  #168 (line in Coconut source)
            for place, cell, x in cells],  #170 (line in Coconut source)
        sheet._replace(  #172 (line in Coconut source)
            borders=borders,  #173 (line in Coconut source)
            fills=fills,  #174 (line in Coconut source)
            fonts=fonts,  #175 (line in Coconut source)
            cellXfs=cell_styles,  #176 (line in Coconut source)
            numFmts=frozendict({**sheet.numFmts, **new_codes})))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_formats)  #111 (line in Coconut source)


def _applied(x: T.Any) -> _coconut.typing.Optional[bool]:  #182 (line in Coconut source)
    return None if x is None else True  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #182 (line in Coconut source)


def _merges(cells: T.Mapping[_Place, FormattedCell]) -> T.List[Range]:  #185 (line in Coconut source)
    return [  #186 (line in Coconut source)
        mkRange((row, column), (row + cell.rowSpan - 1, column + cell.colSpan - 1))  #187 (line in Coconut source)
        for (row, column), cell in sorted(cells.items(), key=_coconut.operator.itemgetter((0)))  #188 (line in Coconut source)
        if cell.rowSpan > 1 or cell.colSpan > 1]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merges)  #185 (line in Coconut source)


def _blocks(cells: T.Mapping[_Place, FormattedCell]) -> T.List[(_coconut.typing.Tuple[_Place, Cell, Format])]:  #193 (line in Coconut source)
    return [  #194 (line in Coconut source)
        x for place, cell in sorted(cells.items(), key=_coconut.operator.itemgetter((0))) for x in _block(place, cell)]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blocks)  #193 (line in Coconut source)


def formatted(cells: T.Mapping[_Place, FormattedCell], sheet: StyleSheet) -> Formatted:  #199 (line in Coconut source)
    """
    formatted :: Map (RowIndex, ColumnIndex) FormattedCell -> StyleSheet -> Formatted
    -- cells with their formats added to a style sheet
    """  #203 (line in Coconut source)
    _coconut_where_styled_0, _coconut_where_styles_0 = _with_formats(_blocks(cells), sheet)  #205 (line in Coconut source)


    return Formatted(frozendict(dict(_coconut_where_styled_0)), _coconut_where_styles_0, _merges(cells))  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatted)  #199 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def formatWorkbook(  #208 (line in Coconut source)
    sheets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Mapping[_Place, FormattedCell]])],  #209 (line in Coconut source)
    initial: StyleSheet  #210 (line in Coconut source)
    ) -> Xlsx:  #211 (line in Coconut source)
    """
    formatWorkbook :: [(Text, Map (RowIndex, ColumnIndex) FormattedCell)] -> StyleSheet -> Xlsx
    """  #214 (line in Coconut source)
    _coconut_where_blocks_0 = [_blocks(cells) for _, cells in sheets]  #228 (line in Coconut source)
    _coconut_where_ends_0 = list(scan((_coconut.operator.add), [len(block) for block in _coconut_where_blocks_0]))  #229 (line in Coconut source)
    _coconut_where_styled_1, _coconut_where_styles_1 = _with_formats([x for block in _coconut_where_blocks_0 for x in block], initial)  #230 (line in Coconut source)


    # The other way:


    return _coconut_tail_call_of(Xlsx)([(  #215 (line in Coconut source)
                name,  #218 (line in Coconut source)
                Worksheet(  #219 (line in Coconut source)
                    cells=frozendict(dict(_coconut_where_styled_1[end - len(block):end])),  #220 (line in Coconut source)
                    merges=_merges(cells)))  #221 (line in Coconut source)
            for (name, cells), block, end in zip(sheets, _coconut_where_blocks_0, _coconut_where_ends_0)],  #224 (line in Coconut source)
        renderStyleSheet(_coconut_where_styles_1))  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatWorkbook)  #208 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def toFormattedCells(  #236 (line in Coconut source)
    cells: CellMap,  #237 (line in Coconut source)
    merges: _coconut.typing.Sequence[Range],  #238 (line in Coconut source)
    sheet: StyleSheet  #239 (line in Coconut source)
    ) -> T.Mapping[_Place, FormattedCell]:  #240 (line in Coconut source)
    """
    toFormattedCells :: CellMap -> [Range] -> StyleSheet -> Map (RowIndex, ColumnIndex) FormattedCell
    """  #243 (line in Coconut source)

    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #245 (line in Coconut source)

    def at(xs: _coconut.typing.Sequence[_coconut_typevar_A_2], i: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[_coconut_typevar_A_2]:  #245 (line in Coconut source)
        return xs[i] if i is not None and 0 <= i < len(xs) else None  #246 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2, "int": lambda: int})  #245 (line in Coconut source)


    @_coconut_tco  #248 (line in Coconut source)
    def number_format(i: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[NumberFormat]:  #248 (line in Coconut source)
        _coconut_where_known_0 = idToStdNumberFormat((0 if i is None else i))  #254 (line in Coconut source)

        if i is None:  #249 (line in Coconut source)
            return None  #248 (line in Coconut source)
        if (isinstance)(_coconut_where_known_0, Just):  #250 (line in Coconut source)
            return _coconut_tail_call_of(StdNumberFormat)(_coconut_where_known_0.x)  #250 (line in Coconut source)
        if i in sheet.numFmts:  #251 (line in Coconut source)
            return _coconut_tail_call_of(UserNumberFormat)(sheet.numFmts[i])  #251 (line in Coconut source)
        return None  #248 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(number_format, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "NumberFormat": lambda: NumberFormat})  #248 (line in Coconut source)


    def format_of(style: _coconut.typing.Optional[CellXf]) -> Format:  #256 (line in Coconut source)
        return Format() if style is None else Format(  #257 (line in Coconut source)
            style.alignment if style.applyAlignment else None,  #258 (line in Coconut source)
            at(sheet.borders, style.borderId) if style.applyBorder else None,  #259 (line in Coconut source)
            at(sheet.fills, style.fillId) if style.applyFill else None,  #260 (line in Coconut source)
            at(sheet.fonts, style.fontId) if style.applyFont else None,  #261 (line in Coconut source)
            number_format(style.numFmtId) if style.applyNumberFormat else None,  #262 (line in Coconut source)
            style.protection,  #263 (line in Coconut source)
            style.pivotButton,  #264 (line in Coconut source)
            style.quotePrefix)  #265 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(format_of, None, lambda: {"_coconut": lambda: _coconut, "CellXf": lambda: CellXf, "Format": lambda: Format})  #256 (line in Coconut source)


    ranges = [  #268 (line in Coconut source)
        found.x  #269 (line in Coconut source)
        for ref in merges  #270 (line in Coconut source)
        for found in (fromRange(ref),)  #271 (line in Coconut source)
        if (isinstance)(found, Just)]  #272 (line in Coconut source)
    covered = {  #274 (line in Coconut source)
        place for (top, left), (bottom, right) in ranges  #275 (line in Coconut source)
        for place in cartesian_product(range(top, bottom + 1), range(left, right + 1))  #276 (line in Coconut source)
        if place != (top, left)}  #277 (line in Coconut source)
    plain = {  #279 (line in Coconut source)
        place: FormattedCell(  #280 (line in Coconut source)
            cell._replace(style=None), format_of(at(sheet.cellXfs, cell.style)))  #281 (line in Coconut source)
        for place, cell in cells.items() if place not in covered}  #283 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #285 (line in Coconut source)
        **plain, **{  #286 (line in Coconut source)
            start: plain.get(start, FormattedCell())._replace(  #288 (line in Coconut source)
                colSpan=end[1] - start[1] + 1, rowSpan=end[0] - start[0] + 1)  #289 (line in Coconut source)
            for start, end in ranges}})  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFormattedCells)  #236 (line in Coconut source)


def conditionallyFormatted(  #296 (line in Coconut source)
    cells: T.Mapping[CellRef, _coconut.typing.Sequence[FormattedCondFmt]],  #297 (line in Coconut source)
    sheet: StyleSheet  #298 (line in Coconut source)
    ) -> CondFormatted:  #299 (line in Coconut source)
    """
    conditionallyFormatted :: Map CellRef [FormattedCondFmt] -> StyleSheet -> CondFormatted
    -- with the places that have the same formats together
    """  #303 (line in Coconut source)
    formats = _with_others(  #304 (line in Coconut source)
        sheet.dxfs,  #305 (line in Coconut source)
        [condition.dxf for conditions in cells.values() for condition in conditions])  #306 (line in Coconut source)
    ids = _positions(formats)  #308 (line in Coconut source)
    rules = [  #309 (line in Coconut source)
        (ref, tuple([  #310 (line in Coconut source)
            CfRule(x.condition, ids[x.dxf], x.priority, x.stopIfTrue) for x in conditions]))  #311 (line in Coconut source)
        for ref, conditions in cells.items()]  #313 (line in Coconut source)
    return CondFormatted(  #315 (line in Coconut source)
        sheet._replace(dxfs=formats),  #316 (line in Coconut source)
        frozendict({  #317 (line in Coconut source)
            tuple(refs): list(same)  #318 (line in Coconut source)
            for same, refs in collectby(_coconut.operator.itemgetter((1)), rules, _coconut.operator.itemgetter((0))).items()}))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conditionallyFormatted)  #296 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "Format",  #325 (line in Coconut source)
    "FormattedCell",  #326 (line in Coconut source)
    "FormattedCondFmt",  #327 (line in Coconut source)
    "Formatted",  #328 (line in Coconut source)
    "CondFormatted",  #329 (line in Coconut source)
    "formatted",  #330 (line in Coconut source)
    "formatWorkbook",  #331 (line in Coconut source)
    "toFormattedCells",  #332 (line in Coconut source)
    "conditionallyFormatted"]  #333 (line in Coconut source)
