#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b3f5cfc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types (the xlsx package): a workbook, its sheets, and everything in
them.

    sheet = Worksheet(cells=frozendict({
        (1, 1): Cell(value=CellText("Ada")),
        (1, 2): Cell(value=CellDouble(1815)),
    }))
    Xlsx([("People", sheet)])

Places are (row, column), from (1, 1) on. Fields don't start with their type's
name (_wsCells is cells), and the ones that are Nothing in Haskell are None.
Codec.Xlsx.Lens has lenses with Haskell's names.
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)
from itertools import groupby as _groupby  #17 (line in Coconut source)
from xml.etree import ElementTree as _ET  #18 (line in Coconut source)

from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Left  #20 (line in Coconut source)
from prelude.base.types import Right  #20 (line in Coconut source)
import prelude.Codec.Xlsx.Types.AutoFilter as _AutoFilter  #21 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Cell as _Cell  #22 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Comment as _Comment  #23 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Common as _Common  #24 (line in Coconut source)
import prelude.Codec.Xlsx.Types.ConditionalFormatting as _ConditionalFormatting  #25 (line in Coconut source)
import prelude.Codec.Xlsx.Types.DataValidation as _DataValidation  #26 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Drawing as _Drawing  #27 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Drawing.Chart as _Chart  #28 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Drawing.Common as _DrawingCommon  #29 (line in Coconut source)
import prelude.Codec.Xlsx.Types.PageSetup as _PageSetup  #30 (line in Coconut source)
import prelude.Codec.Xlsx.Types.PivotTable as _PivotTable  #31 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Protection as _Protection  #32 (line in Coconut source)
import prelude.Codec.Xlsx.Types.RichText as _RichText  #33 (line in Coconut source)
import prelude.Codec.Xlsx.Types.SheetViews as _SheetViews  #34 (line in Coconut source)
import prelude.Codec.Xlsx.Types.StyleSheet as _StyleSheet  #35 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Table as _Table  #36 (line in Coconut source)
import prelude.Codec.Xlsx.Types.Variant as _Variant  #37 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.AutoFilter")  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Codec.Xlsx.Types.AutoFilter import *  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #38 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Cell")  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Cell import *  # NOQA (re-exported)  #39 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #39 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Comment")  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Comment import *  # NOQA (re-exported)  #40 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (re-exported)  #40 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Common")  # NOQA (re-exported)  #41 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Common import *  # NOQA (re-exported)  #41 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (re-exported)  #41 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.ConditionalFormatting")  # NOQA (re-exported)  #42 (line in Coconut source)
from prelude.Codec.Xlsx.Types.ConditionalFormatting import *  # NOQA (re-exported)  #42 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (re-exported)  #42 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.DataValidation")  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Codec.Xlsx.Types.DataValidation import *  # NOQA (re-exported)  #43 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (re-exported)  #43 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Drawing")  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing import *  # NOQA (re-exported)  #44 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (re-exported)  #44 (line in Coconut source)
_coconut_star_import_7 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Drawing.Chart")  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Chart import *  # NOQA (re-exported)  #45 (line in Coconut source)
_coconut_star_import_7.finish()  # NOQA (re-exported)  #45 (line in Coconut source)
_coconut_star_import_8 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Drawing.Common")  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import *  # NOQA (re-exported)  #46 (line in Coconut source)
_coconut_star_import_8.finish()  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NAMESPACES  #47 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NONE  #47 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #47 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Invalid  #47 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Part  #47 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import document  #47 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import is_named  #47 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import rendered  #47 (line in Coconut source)
_coconut_star_import_9 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.PageSetup")  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Codec.Xlsx.Types.PageSetup import *  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_9.finish()  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_10 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.PivotTable")  # NOQA (re-exported)  #51 (line in Coconut source)
from prelude.Codec.Xlsx.Types.PivotTable import *  # NOQA (re-exported)  #51 (line in Coconut source)
_coconut_star_import_10.finish()  # NOQA (re-exported)  #51 (line in Coconut source)
_coconut_star_import_11 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Protection")  # NOQA (re-exported)  #52 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Protection import *  # NOQA (re-exported)  #52 (line in Coconut source)
_coconut_star_import_11.finish()  # NOQA (re-exported)  #52 (line in Coconut source)
_coconut_star_import_12 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.RichText")  # NOQA (re-exported)  #53 (line in Coconut source)
from prelude.Codec.Xlsx.Types.RichText import *  # NOQA (re-exported)  #53 (line in Coconut source)
_coconut_star_import_12.finish()  # NOQA (re-exported)  #53 (line in Coconut source)
_coconut_star_import_13 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.SheetViews")  # NOQA (re-exported)  #54 (line in Coconut source)
from prelude.Codec.Xlsx.Types.SheetViews import *  # NOQA (re-exported)  #54 (line in Coconut source)
_coconut_star_import_13.finish()  # NOQA (re-exported)  #54 (line in Coconut source)
_coconut_star_import_14 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.StyleSheet")  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.Codec.Xlsx.Types.StyleSheet import *  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_14.finish()  # NOQA (re-exported)  #55 (line in Coconut source)
_coconut_star_import_15 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Table")  # NOQA (re-exported)  #56 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Table import *  # NOQA (re-exported)  #56 (line in Coconut source)
_coconut_star_import_15.finish()  # NOQA (re-exported)  #56 (line in Coconut source)
_coconut_star_import_16 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Xlsx.Types.Variant")  # NOQA (re-exported)  #57 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Variant import *  # NOQA (re-exported)  #57 (line in Coconut source)
_coconut_star_import_16.finish()  # NOQA (re-exported)  #57 (line in Coconut source)


class _coconut_union_RowHeight(_coconut.union_base):  #60 (line in Coconut source)
    """
    data RowHeight = CustomHeight Double | AutomaticHeight Double
    -- in points, and whether someone chose it
    """  #64 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CustomHeight], _coconut.typing.Type[AutomaticHeight]], ...]]'  #60 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RowHeight]]'  #60 (line in Coconut source)
    else:  #60 (line in Coconut source)
        _coconut_union_variants = ('CustomHeight', 'AutomaticHeight')  #60 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RowHeight = _coconut.class_named(_coconut_py_str('RowHeight'))(_coconut_union_RowHeight)  #60 (line in Coconut source)
class CustomHeight(_coconut_union_RowHeight, _coconut.NamedTuple("CustomHeight", [("height", 'float')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('height',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        height: float  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (height,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('height',))  #65 (line in Coconut source)
class AutomaticHeight(_coconut_union_RowHeight, _coconut.NamedTuple("AutomaticHeight", [("height", 'float')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('height',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        height: float  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (height,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('height',))  #66 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    RowHeight: _coconut.typing.TypeAlias = CustomHeight | AutomaticHeight  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_union_RowHeight.__union_variants__ = (CustomHeight, AutomaticHeight)  #60 (line in Coconut source)
    _coconut_union_RowHeight.__union__ = _coconut_union_RowHeight  #60 (line in Coconut source)
    RowHeight = _coconut_union_RowHeight  #60 (line in Coconut source)

class RowProperties(_coconut.NamedTuple("RowProperties", [("height", '_coconut.typing.Optional[RowHeight]'), ("style", '_coconut.typing.Optional[int]'), ("hidden", 'bool')])):  #69 (line in Coconut source)
    """
    data RowProperties = RowProps { rowHeight, rowStyle, rowHidden }
    """  #72 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('height', 'style', 'hidden')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        height: _coconut.typing.Optional[RowHeight]  #69 (line in Coconut source)
        style: _coconut.typing.Optional[int]  #69 (line in Coconut source)
        hidden: bool  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (height, style, hidden,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    def __new__(cls, height: _coconut.typing.Optional[RowHeight]=None, style: _coconut.typing.Optional[int]=None, hidden: bool=False):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (height, style, hidden))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #69 (line in Coconut source)
        _field_defaults = {"height": __new__.__defaults__[0], "style": __new__.__defaults__[1], "hidden": __new__.__defaults__[2]}  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('height', 'style', 'hidden'))  #69 (line in Coconut source)

class ColumnsProperties(_coconut.NamedTuple("ColumnsProperties", [("min", 'int'), ("max", 'int'), ("width", '_coconut.typing.Optional[float]'), ("style", '_coconut.typing.Optional[int]'), ("hidden", 'bool'), ("collapsed", 'bool'), ("bestFit", 'bool')]),  #75 (line in Coconut source)
    Part):  #83 (line in Coconut source)
    """
    data ColumnsProperties
    -- of the columns from min to max, whose width is in characters
    """  #87 (line in Coconut source)

    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('min', 'max', 'width', 'style', 'hidden', 'collapsed', 'bestFit')  #75 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        min: int  #75 (line in Coconut source)
        max: int  #75 (line in Coconut source)
        width: _coconut.typing.Optional[float]  #75 (line in Coconut source)
        style: _coconut.typing.Optional[int]  #75 (line in Coconut source)
        hidden: bool  #75 (line in Coconut source)
        collapsed: bool  #75 (line in Coconut source)
        bestFit: bool  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (min, max, width, style, hidden, collapsed, bestFit,) = _coconut.data_field_getters(7)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #75 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #75 (line in Coconut source)
        __iter_getitem__ = None  #75 (line in Coconut source)
    def __new__(cls,  #75 (line in Coconut source)
        min: int,  #76 (line in Coconut source)
        max: int,  #77 (line in Coconut source)
        width: _coconut.typing.Optional[float]=None,  #78 (line in Coconut source)
        style: _coconut.typing.Optional[int]=None,  #79 (line in Coconut source)
        hidden: bool=False,  #80 (line in Coconut source)
        collapsed: bool=False,  #81 (line in Coconut source)
        bestFit: bool=False):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (min, max, width, style, hidden, collapsed, bestFit))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4]}  #75 (line in Coconut source)
        _field_defaults = {"width": __new__.__defaults__[0], "style": __new__.__defaults__[1], "hidden": __new__.__defaults__[2], "collapsed": __new__.__defaults__[3], "bestFit": __new__.__defaults__[4]}  #75 (line in Coconut source)

    @_coconut_tco  #89 (line in Coconut source)
    def __toXML__(self, name: str, *_: T.Any) -> str:  #89 (line in Coconut source)
        return _coconut_tail_call_of(Part.__toXML__)(  #89 (line in Coconut source)
            self, name, {"customWidth": None if self.width is None else True})  #90 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('min', 'max', 'width', 'style', 'hidden', 'collapsed', 'bestFit'))  #89 (line in Coconut source)

if TYPE_CHECKING:  #94 (line in Coconut source)
    SheetState = _coconut.TypeAliasType("SheetState", 'T.Literal["visible", "hidden", "veryHidden"]')  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    SheetState = _coconut_type_alias('SheetState', 'T.Literal["visible", "hidden", "veryHidden"]', _coconut.globals())  #94 (line in Coconut source)



class Worksheet(_coconut.NamedTuple("Worksheet", [("columnsProperties", '_coconut.typing.Sequence[ColumnsProperties]'), ("rowPropertiesMap", 'T.Mapping[RowIndex, RowProperties]'), ("cells", 'CellMap'), ("drawing", '_coconut.typing.Optional[Drawing]'), ("merges", '_coconut.typing.Sequence[Range]'), ("sheetViews", '_coconut.typing.Optional[_coconut.typing.Sequence[SheetView]]'), ("pageSetup", '_coconut.typing.Optional[PageSetup]'), ("conditionalFormattings", 'T.Mapping[SqRef, ConditionalFormatting]'), ("dataValidations", 'T.Mapping[SqRef, DataValidation]'), ("pivotTables", '_coconut.typing.Sequence[PivotTable]'), ("autoFilter", '_coconut.typing.Optional[AutoFilter]'), ("tables", '_coconut.typing.Sequence[Table]'), ("protection", '_coconut.typing.Optional[SheetProtection]'), ("sharedFormulas", 'T.Mapping[SharedFormulaIndex, SharedFormulaOptions]'), ("state", 'SheetState')])):  #97 (line in Coconut source)
    """
    data Worksheet
    """  #116 (line in Coconut source)


    #: emptyStyles :: Styles
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('columnsProperties', 'rowPropertiesMap', 'cells', 'drawing', 'merges', 'sheetViews', 'pageSetup', 'conditionalFormattings', 'dataValidations', 'pivotTables', 'autoFilter', 'tables', 'protection', 'sharedFormulas', 'state')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        columnsProperties: _coconut.typing.Sequence[ColumnsProperties]  #97 (line in Coconut source)
        rowPropertiesMap: T.Mapping[RowIndex, RowProperties]  #97 (line in Coconut source)
        cells: CellMap  #97 (line in Coconut source)
        drawing: _coconut.typing.Optional[Drawing]  #97 (line in Coconut source)
        merges: _coconut.typing.Sequence[Range]  #97 (line in Coconut source)
        sheetViews: _coconut.typing.Optional[_coconut.typing.Sequence[SheetView]]  #97 (line in Coconut source)
        pageSetup: _coconut.typing.Optional[PageSetup]  #97 (line in Coconut source)
        conditionalFormattings: T.Mapping[SqRef, ConditionalFormatting]  #97 (line in Coconut source)
        dataValidations: T.Mapping[SqRef, DataValidation]  #97 (line in Coconut source)
        pivotTables: _coconut.typing.Sequence[PivotTable]  #97 (line in Coconut source)
        autoFilter: _coconut.typing.Optional[AutoFilter]  #97 (line in Coconut source)
        tables: _coconut.typing.Sequence[Table]  #97 (line in Coconut source)
        protection: _coconut.typing.Optional[SheetProtection]  #97 (line in Coconut source)
        sharedFormulas: T.Mapping[SharedFormulaIndex, SharedFormulaOptions]  #97 (line in Coconut source)
        state: SheetState  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (columnsProperties, rowPropertiesMap, cells, drawing, merges, sheetViews, pageSetup, conditionalFormattings, dataValidations, pivotTables, autoFilter, tables, protection, sharedFormulas, state,) = _coconut.data_field_getters(15)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    def __new__(cls,  #97 (line in Coconut source)
        columnsProperties: _coconut.typing.Sequence[ColumnsProperties]=NONE,  #98 (line in Coconut source)
        rowPropertiesMap: T.Mapping[RowIndex, RowProperties]=frozendict(),  #99 (line in Coconut source)
        cells: CellMap=frozendict(),  #100 (line in Coconut source)
        drawing: _coconut.typing.Optional[Drawing]=None,  #101 (line in Coconut source)
        merges: _coconut.typing.Sequence[Range]=NONE,  #102 (line in Coconut source)
        sheetViews: _coconut.typing.Optional[_coconut.typing.Sequence[SheetView]]=None,  #103 (line in Coconut source)
        pageSetup: _coconut.typing.Optional[PageSetup]=None,  #104 (line in Coconut source)
        conditionalFormattings: T.Mapping[SqRef, ConditionalFormatting]=frozendict(),  #105 (line in Coconut source)
        dataValidations: T.Mapping[SqRef, DataValidation]=frozendict(),  #106 (line in Coconut source)
        pivotTables: _coconut.typing.Sequence[PivotTable]=NONE,  #107 (line in Coconut source)
        autoFilter: _coconut.typing.Optional[AutoFilter]=None,  #108 (line in Coconut source)
        tables: _coconut.typing.Sequence[Table]=NONE,  #109 (line in Coconut source)
        protection: _coconut.typing.Optional[SheetProtection]=None,  #110 (line in Coconut source)
        sharedFormulas: T.Mapping[SharedFormulaIndex, SharedFormulaOptions]=frozendict(),  #111 (line in Coconut source)
        state: SheetState="visible"):  #112 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (columnsProperties, rowPropertiesMap, cells, drawing, merges, sheetViews, pageSetup, conditionalFormattings, dataValidations, pivotTables, autoFilter, tables, protection, sharedFormulas, state))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14]}  #97 (line in Coconut source)
        _field_defaults = {"columnsProperties": __new__.__defaults__[0], "rowPropertiesMap": __new__.__defaults__[1], "cells": __new__.__defaults__[2], "drawing": __new__.__defaults__[3], "merges": __new__.__defaults__[4], "sheetViews": __new__.__defaults__[5], "pageSetup": __new__.__defaults__[6], "conditionalFormattings": __new__.__defaults__[7], "dataValidations": __new__.__defaults__[8], "pivotTables": __new__.__defaults__[9], "autoFilter": __new__.__defaults__[10], "tables": __new__.__defaults__[11], "protection": __new__.__defaults__[12], "sharedFormulas": __new__.__defaults__[13], "state": __new__.__defaults__[14]}  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('columnsProperties', 'rowPropertiesMap', 'cells', 'drawing', 'merges', 'sheetViews', 'pageSetup', 'conditionalFormattings', 'dataValidations', 'pivotTables', 'autoFilter', 'tables', 'protection', 'sharedFormulas', 'state'))  #97 (line in Coconut source)

emptyStyles = document("=", "styleSheet", {})  #120 (line in Coconut source)


#: newtype DefinedNames = DefinedNames [(Text, Maybe Text, Text)]
#: -- each name, the position of the sheet that it's for, if it's only for one,
#: -- and what it stands for
if TYPE_CHECKING:  #126 (line in Coconut source)
    DefinedNames = _coconut.TypeAliasType("DefinedNames", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], str])]')  # type: _coconut.typing.TypeAlias  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    DefinedNames = _coconut_type_alias('DefinedNames', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str], str])]', _coconut.globals())  #126 (line in Coconut source)



class Xlsx(_coconut.NamedTuple("Xlsx", [("sheets", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Worksheet])]'), ("styles", 'bytes'), ("definedNames", 'DefinedNames'), ("customProperties", 'T.Mapping[str, Variant]'), ("dateBase", 'DateBase')])):  #129 (line in Coconut source)
    """
    data Xlsx
    -- a workbook; its styles are what renderStyleSheet makes of a StyleSheet
    -- (Haskell's Styles)
    """  #140 (line in Coconut source)


    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('sheets', 'styles', 'definedNames', 'customProperties', 'dateBase')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        sheets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Worksheet])]  #129 (line in Coconut source)
        styles: bytes  #129 (line in Coconut source)
        definedNames: DefinedNames  #129 (line in Coconut source)
        customProperties: T.Mapping[str, Variant]  #129 (line in Coconut source)
        dateBase: DateBase  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sheets, styles, definedNames, customProperties, dateBase,) = _coconut.data_field_getters(5)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    def __new__(cls,  #129 (line in Coconut source)
        sheets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Worksheet])]=NONE,  #130 (line in Coconut source)
        styles: bytes=emptyStyles,  #131 (line in Coconut source)
        definedNames: DefinedNames=NONE,  #132 (line in Coconut source)
        customProperties: T.Mapping[str, Variant]=frozendict(),  #133 (line in Coconut source)
        dateBase: DateBase=DateBase1900()):  #134 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sheets, styles, definedNames, customProperties, dateBase))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #129 (line in Coconut source)
        _field_defaults = {"sheets": __new__.__defaults__[0], "styles": __new__.__defaults__[1], "definedNames": __new__.__defaults__[2], "customProperties": __new__.__defaults__[3], "dateBase": __new__.__defaults__[4]}  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sheets', 'styles', 'definedNames', 'customProperties', 'dateBase'))  #129 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def renderStyleSheet(sheet: StyleSheet) -> bytes:  #143 (line in Coconut source)
    """
    renderStyleSheet :: StyleSheet -> Styles
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(rendered)(sheet.__toXML__("styleSheet", {"xmlns": NAMESPACES[""]}))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderStyleSheet)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def parseStyleSheet(styles: bytes) -> Either[Exception, StyleSheet]:  #150 (line in Coconut source)
    """
    parseStyleSheet :: Styles -> Either SomeException StyleSheet
    """  #153 (line in Coconut source)
    try:  #154 (line in Coconut source)
        root: Element = _ET.fromstring(styles)  #155 (line in Coconut source)
        if not (is_named)(root, "styleSheet"):  #156 (line in Coconut source)
            raise Invalid("not a style sheet")  #157 (line in Coconut source)
        return Right(StyleSheet.__fromXML__(root))  #158 (line in Coconut source)
    except (_ET.ParseError, Invalid) as err:  #159 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStyleSheet)  #150 (line in Coconut source)


def toRows(cells: CellMap) -> T.List[(_coconut.typing.Tuple[RowIndex, T.List[(_coconut.typing.Tuple[ColumnIndex, Cell])]])]:  #163 (line in Coconut source)
    """
    toRows :: CellMap -> [(RowIndex, [(ColumnIndex, Cell)])]
    """  #166 (line in Coconut source)
    return [  #167 (line in Coconut source)
        (row, [(column, cell) for (_, column), cell in inside])  #168 (line in Coconut source)
        for row, inside in _groupby(sorted(cells.items(), key=_coconut.operator.itemgetter((0))), lambda x: x[0][0])]  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRows)  #163 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def fromRows(rows: _coconut.typing.Iterable[(_coconut.typing.Tuple[RowIndex, _coconut.typing.Iterable[(_coconut.typing.Tuple[ColumnIndex, Cell])]])]) -> CellMap:  #173 (line in Coconut source)
    """
    fromRows :: [(RowIndex, [(ColumnIndex, Cell)])] -> CellMap
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({(row, column): cell for row, cells in rows for column, cell in cells})  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRows)  #173 (line in Coconut source)


__all__ = [  #180 (line in Coconut source)
    "RowHeight",  #181 (line in Coconut source)
    "CustomHeight",  #182 (line in Coconut source)
    "AutomaticHeight",  #183 (line in Coconut source)
    "RowProperties",  #184 (line in Coconut source)
    "ColumnsProperties",  #185 (line in Coconut source)
    "SheetState",  #186 (line in Coconut source)
    "Worksheet",  #187 (line in Coconut source)
    "emptyStyles",  #188 (line in Coconut source)
    "DefinedNames",  #189 (line in Coconut source)
    "Xlsx",  #190 (line in Coconut source)
    "renderStyleSheet",  #191 (line in Coconut source)
    "parseStyleSheet",  #192 (line in Coconut source)
    "toRows",  #193 (line in Coconut source)
    "fromRows"]  #194 (line in Coconut source)
__all__.extend(_AutoFilter.__all__)  # NOQA (re-exported; pyright reads this form)  #196 (line in Coconut source)
__all__.extend(_Cell.__all__)  # NOQA (re-exported; pyright reads this form)  #197 (line in Coconut source)
__all__.extend(_Comment.__all__)  # NOQA (re-exported; pyright reads this form)  #198 (line in Coconut source)
__all__.extend(_Common.__all__)  # NOQA (re-exported; pyright reads this form)  #199 (line in Coconut source)
__all__.extend(_ConditionalFormatting.__all__)  # NOQA (re-exported; pyright reads this form)  #200 (line in Coconut source)
__all__.extend(_DataValidation.__all__)  # NOQA (re-exported; pyright reads this form)  #201 (line in Coconut source)
__all__.extend(_Drawing.__all__)  # NOQA (re-exported; pyright reads this form)  #202 (line in Coconut source)
__all__.extend(_Chart.__all__)  # NOQA (re-exported; pyright reads this form)  #203 (line in Coconut source)
__all__.extend(_DrawingCommon.__all__)  # NOQA (re-exported; pyright reads this form)  #204 (line in Coconut source)
__all__.extend(_PageSetup.__all__)  # NOQA (re-exported; pyright reads this form)  #205 (line in Coconut source)
__all__.extend(_PivotTable.__all__)  # NOQA (re-exported; pyright reads this form)  #206 (line in Coconut source)
__all__.extend(_Protection.__all__)  # NOQA (re-exported; pyright reads this form)  #207 (line in Coconut source)
__all__.extend(_RichText.__all__)  # NOQA (re-exported; pyright reads this form)  #208 (line in Coconut source)
__all__.extend(_SheetViews.__all__)  # NOQA (re-exported; pyright reads this form)  #209 (line in Coconut source)
__all__.extend(_StyleSheet.__all__)  # NOQA (re-exported; pyright reads this form)  #210 (line in Coconut source)
__all__.extend(_Table.__all__)  # NOQA (re-exported; pyright reads this form)  #211 (line in Coconut source)
__all__.extend(_Variant.__all__)  # NOQA (re-exported; pyright reads this form)  #212 (line in Coconut source)
