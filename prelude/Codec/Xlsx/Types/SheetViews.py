#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94984099

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/SheetViews.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.SheetViews (the xlsx package): how a sheet is shown: how
large, which rows and columns stay where they are, and what's selected.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Codec.Xlsx.Types.Common import CellRef  #8 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Common import SqRef  #8 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NONE  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Attribute  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Part  #9 (line in Coconut source)

if TYPE_CHECKING:  #11 (line in Coconut source)
    SheetViewType = _coconut.TypeAliasType("SheetViewType", 'T.Literal["normal", "pageBreakPreview", "pageLayout"]')  # type: _coconut.typing.TypeAlias  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    SheetViewType = _coconut_type_alias('SheetViewType', 'T.Literal["normal", "pageBreakPreview", "pageLayout"]', _coconut.globals())  #11 (line in Coconut source)

if TYPE_CHECKING:  #12 (line in Coconut source)
    PaneType = _coconut.TypeAliasType("PaneType", 'T.Literal["bottomLeft", "bottomRight", "topLeft", "topRight"]')  # type: _coconut.typing.TypeAlias  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    PaneType = _coconut_type_alias('PaneType', 'T.Literal["bottomLeft", "bottomRight", "topLeft", "topRight"]', _coconut.globals())  #12 (line in Coconut source)

if TYPE_CHECKING:  #13 (line in Coconut source)
    PaneState = _coconut.TypeAliasType("PaneState", 'T.Literal["frozen", "frozenSplit", "split"]')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    PaneState = _coconut_type_alias('PaneState', 'T.Literal["frozen", "frozenSplit", "split"]', _coconut.globals())  #13 (line in Coconut source)



class Pane(_coconut.NamedTuple("Pane", [("xSplit", '_coconut.typing.Optional[float]'), ("ySplit", '_coconut.typing.Optional[float]'), ("topLeftCell", '_coconut.typing.Optional[CellRef]'), ("activePane", '_coconut.typing.Optional[PaneType]'), ("state", '_coconut.typing.Optional[PaneState]')]),  #16 (line in Coconut source)
    Part):  #22 (line in Coconut source)
    """
    data Pane
    -- Pane(ySplit=1, topLeftCell="A2", activePane="bottomLeft", state="frozen")
    -- keeps the first row where it is
    """  #27 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('xSplit', 'ySplit', 'topLeftCell', 'activePane', 'state')  #16 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        xSplit: _coconut.typing.Optional[float]  #16 (line in Coconut source)
        ySplit: _coconut.typing.Optional[float]  #16 (line in Coconut source)
        topLeftCell: _coconut.typing.Optional[CellRef]  #16 (line in Coconut source)
        activePane: _coconut.typing.Optional[PaneType]  #16 (line in Coconut source)
        state: _coconut.typing.Optional[PaneState]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xSplit, ySplit, topLeftCell, activePane, state,) = _coconut.data_field_getters(5)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #16 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #16 (line in Coconut source)
        __iter_getitem__ = None  #16 (line in Coconut source)
    def __new__(cls,  #16 (line in Coconut source)
        xSplit: _coconut.typing.Optional[float]=None,  #17 (line in Coconut source)
        ySplit: _coconut.typing.Optional[float]=None,  #18 (line in Coconut source)
        topLeftCell: _coconut.typing.Optional[CellRef]=None,  #19 (line in Coconut source)
        activePane: _coconut.typing.Optional[PaneType]=None,  #20 (line in Coconut source)
        state: _coconut.typing.Optional[PaneState]=None):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (xSplit, ySplit, topLeftCell, activePane, state))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #16 (line in Coconut source)
        _field_defaults = {"xSplit": __new__.__defaults__[0], "ySplit": __new__.__defaults__[1], "topLeftCell": __new__.__defaults__[2], "activePane": __new__.__defaults__[3], "state": __new__.__defaults__[4]}  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xSplit', 'ySplit', 'topLeftCell', 'activePane', 'state'))  #16 (line in Coconut source)

class Selection(_coconut.NamedTuple("Selection", [("pane", '_coconut.typing.Optional[PaneType]'), ("activeCell", '_coconut.typing.Optional[CellRef]'), ("activeCellId", '_coconut.typing.Optional[int]'), ("sqref", '_coconut.typing.Optional[SqRef]')]),  #30 (line in Coconut source)
    Part):  #35 (line in Coconut source)
    """data Selection"""  #36 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('pane', 'activeCell', 'activeCellId', 'sqref')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        pane: _coconut.typing.Optional[PaneType]  #30 (line in Coconut source)
        activeCell: _coconut.typing.Optional[CellRef]  #30 (line in Coconut source)
        activeCellId: _coconut.typing.Optional[int]  #30 (line in Coconut source)
        sqref: _coconut.typing.Optional[SqRef]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pane, activeCell, activeCellId, sqref,) = _coconut.data_field_getters(4)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        pane: _coconut.typing.Optional[PaneType]=None,  #31 (line in Coconut source)
        activeCell: _coconut.typing.Optional[CellRef]=None,  #32 (line in Coconut source)
        activeCellId: _coconut.typing.Optional[int]=None,  #33 (line in Coconut source)
        sqref: _coconut.typing.Optional[SqRef]=None):  #34 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (pane, activeCell, activeCellId, sqref))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #30 (line in Coconut source)
        _field_defaults = {"pane": __new__.__defaults__[0], "activeCell": __new__.__defaults__[1], "activeCellId": __new__.__defaults__[2], "sqref": __new__.__defaults__[3]}  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pane', 'activeCell', 'activeCellId', 'sqref'))  #30 (line in Coconut source)

class SheetView(_coconut.NamedTuple("SheetView", [("windowProtection", '_coconut.typing.Optional[bool]'), ("showFormulas", '_coconut.typing.Optional[bool]'), ("showGridLines", '_coconut.typing.Optional[bool]'), ("showRowColHeaders", '_coconut.typing.Optional[bool]'), ("showZeros", '_coconut.typing.Optional[bool]'), ("rightToLeft", '_coconut.typing.Optional[bool]'), ("tabSelected", '_coconut.typing.Optional[bool]'), ("showRuler", '_coconut.typing.Optional[bool]'), ("showOutlineSymbols", '_coconut.typing.Optional[bool]'), ("defaultGridColor", '_coconut.typing.Optional[bool]'), ("showWhiteSpace", '_coconut.typing.Optional[bool]'), ("view", '_coconut.typing.Optional[SheetViewType]'), ("topLeftCell", '_coconut.typing.Optional[CellRef]'), ("colorId", '_coconut.typing.Optional[int]'), ("zoomScale", '_coconut.typing.Optional[int]'), ("zoomScaleNormal", '_coconut.typing.Optional[int]'), ("zoomScaleSheetLayoutView", '_coconut.typing.Optional[int]'), ("zoomScalePageLayoutView", '_coconut.typing.Optional[int]'), ("workbookViewId", '_coconut.typing.Union[T.Annotated[int, Attribute(always=True)]]'), ("pane", '_coconut.typing.Optional[Pane]'), ("selection", '_coconut.typing.Sequence[Selection]')]),  #39 (line in Coconut source)
    Part):  #61 (line in Coconut source)
    """
    data SheetView
    -- view is Haskell's sheetViewType
    """  #65 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('windowProtection', 'showFormulas', 'showGridLines', 'showRowColHeaders', 'showZeros', 'rightToLeft', 'tabSelected', 'showRuler', 'showOutlineSymbols', 'defaultGridColor', 'showWhiteSpace', 'view', 'topLeftCell', 'colorId', 'zoomScale', 'zoomScaleNormal', 'zoomScaleSheetLayoutView', 'zoomScalePageLayoutView', 'workbookViewId', 'pane', 'selection')  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        windowProtection: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        showFormulas: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        showGridLines: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        showRowColHeaders: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        showZeros: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        rightToLeft: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        tabSelected: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        showRuler: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        showOutlineSymbols: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        defaultGridColor: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        showWhiteSpace: _coconut.typing.Optional[bool]  #39 (line in Coconut source)
        view: _coconut.typing.Optional[SheetViewType]  #39 (line in Coconut source)
        topLeftCell: _coconut.typing.Optional[CellRef]  #39 (line in Coconut source)
        colorId: _coconut.typing.Optional[int]  #39 (line in Coconut source)
        zoomScale: _coconut.typing.Optional[int]  #39 (line in Coconut source)
        zoomScaleNormal: _coconut.typing.Optional[int]  #39 (line in Coconut source)
        zoomScaleSheetLayoutView: _coconut.typing.Optional[int]  #39 (line in Coconut source)
        zoomScalePageLayoutView: _coconut.typing.Optional[int]  #39 (line in Coconut source)
        workbookViewId: T.Annotated[int, Attribute(always=True)]  #39 (line in Coconut source)
        pane: _coconut.typing.Optional[Pane]  #39 (line in Coconut source)
        selection: _coconut.typing.Sequence[Selection]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (windowProtection, showFormulas, showGridLines, showRowColHeaders, showZeros, rightToLeft, tabSelected, showRuler, showOutlineSymbols, defaultGridColor, showWhiteSpace, view, topLeftCell, colorId, zoomScale, zoomScaleNormal, zoomScaleSheetLayoutView, zoomScalePageLayoutView, workbookViewId, pane, selection,) = _coconut.data_field_getters(21)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)
    def __new__(cls,  #39 (line in Coconut source)
        windowProtection: _coconut.typing.Optional[bool]=None,  #40 (line in Coconut source)
        showFormulas: _coconut.typing.Optional[bool]=None,  #41 (line in Coconut source)
        showGridLines: _coconut.typing.Optional[bool]=None,  #42 (line in Coconut source)
        showRowColHeaders: _coconut.typing.Optional[bool]=None,  #43 (line in Coconut source)
        showZeros: _coconut.typing.Optional[bool]=None,  #44 (line in Coconut source)
        rightToLeft: _coconut.typing.Optional[bool]=None,  #45 (line in Coconut source)
        tabSelected: _coconut.typing.Optional[bool]=None,  #46 (line in Coconut source)
        showRuler: _coconut.typing.Optional[bool]=None,  #47 (line in Coconut source)
        showOutlineSymbols: _coconut.typing.Optional[bool]=None,  #48 (line in Coconut source)
        defaultGridColor: _coconut.typing.Optional[bool]=None,  #49 (line in Coconut source)
        showWhiteSpace: _coconut.typing.Optional[bool]=None,  #50 (line in Coconut source)
        view: _coconut.typing.Optional[SheetViewType]=None,  #51 (line in Coconut source)
        topLeftCell: _coconut.typing.Optional[CellRef]=None,  #52 (line in Coconut source)
        colorId: _coconut.typing.Optional[int]=None,  #53 (line in Coconut source)
        zoomScale: _coconut.typing.Optional[int]=None,  #54 (line in Coconut source)
        zoomScaleNormal: _coconut.typing.Optional[int]=None,  #55 (line in Coconut source)
        zoomScaleSheetLayoutView: _coconut.typing.Optional[int]=None,  #56 (line in Coconut source)
        zoomScalePageLayoutView: _coconut.typing.Optional[int]=None,  #57 (line in Coconut source)
        workbookViewId: T.Annotated[int, Attribute(always=True)]=0,  #58 (line in Coconut source)
        pane: _coconut.typing.Optional[Pane]=None,  #59 (line in Coconut source)
        selection: _coconut.typing.Sequence[Selection]=NONE):  #60 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (windowProtection, showFormulas, showGridLines, showRowColHeaders, showZeros, rightToLeft, tabSelected, showRuler, showOutlineSymbols, defaultGridColor, showWhiteSpace, view, topLeftCell, colorId, zoomScale, zoomScaleNormal, zoomScaleSheetLayoutView, zoomScalePageLayoutView, workbookViewId, pane, selection))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20]}  #39 (line in Coconut source)
        _field_defaults = {"windowProtection": __new__.__defaults__[0], "showFormulas": __new__.__defaults__[1], "showGridLines": __new__.__defaults__[2], "showRowColHeaders": __new__.__defaults__[3], "showZeros": __new__.__defaults__[4], "rightToLeft": __new__.__defaults__[5], "tabSelected": __new__.__defaults__[6], "showRuler": __new__.__defaults__[7], "showOutlineSymbols": __new__.__defaults__[8], "defaultGridColor": __new__.__defaults__[9], "showWhiteSpace": __new__.__defaults__[10], "view": __new__.__defaults__[11], "topLeftCell": __new__.__defaults__[12], "colorId": __new__.__defaults__[13], "zoomScale": __new__.__defaults__[14], "zoomScaleNormal": __new__.__defaults__[15], "zoomScaleSheetLayoutView": __new__.__defaults__[16], "zoomScalePageLayoutView": __new__.__defaults__[17], "workbookViewId": __new__.__defaults__[18], "pane": __new__.__defaults__[19], "selection": __new__.__defaults__[20]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('windowProtection', 'showFormulas', 'showGridLines', 'showRowColHeaders', 'showZeros', 'rightToLeft', 'tabSelected', 'showRuler', 'showOutlineSymbols', 'defaultGridColor', 'showWhiteSpace', 'view', 'topLeftCell', 'colorId', 'zoomScale', 'zoomScaleNormal', 'zoomScaleSheetLayoutView', 'zoomScalePageLayoutView', 'workbookViewId', 'pane', 'selection'))  #39 (line in Coconut source)

__all__ = [  #68 (line in Coconut source)
    "SheetViewType",  #69 (line in Coconut source)
    "PaneType",  #70 (line in Coconut source)
    "PaneState",  #71 (line in Coconut source)
    "Pane",  #72 (line in Coconut source)
    "Selection",  #73 (line in Coconut source)
    "SheetView"]  #74 (line in Coconut source)
