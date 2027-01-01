#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd9455c0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/PivotTable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.PivotTable (the xlsx package): tables that summarize what's in
a range of cells, whose first row has the names of its fields.

    PivotTable(
        "Sales", srcSheet="Data", srcRef="A1:C100", location="A3:D20",
        fields=[PivotFieldInfo("Year"), PivotFieldInfo("Shop"), PivotFieldInfo("Sum")],
        rowFields=[FieldPosition("Shop")], columnFields=[FieldPosition("Year")],
        dataFields=[DataField("Sum", "Sum of sales")],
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Codec.Xlsx.Types.Common import CellRef  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Common import CellValue  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Common import Range  #15 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NONE  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Codes  #16 (line in Coconut source)

if TYPE_CHECKING:  #18 (line in Coconut source)
    FieldSortType = _coconut.TypeAliasType("FieldSortType", 'T.Literal["manual", "ascending", "descending"]')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    FieldSortType = _coconut_type_alias('FieldSortType', 'T.Literal["manual", "ascending", "descending"]', _coconut.globals())  #18 (line in Coconut source)

#: newtype PivotFieldName = PivotFieldName Text
if TYPE_CHECKING:  #20 (line in Coconut source)
    PivotFieldName = _coconut.TypeAliasType("PivotFieldName", 'str')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    PivotFieldName = _coconut_type_alias('PivotFieldName', 'str', _coconut.globals())  #20 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    ConsolidateFunction = _coconut.TypeAliasType("ConsolidateFunction", 'T.Annotated[T.Literal["average", "count", "countNums", "maximum", "minimum", "product", "stdDev", "stdDevP", "sum", "variance", "varP",], Codes({"average": "average", "count": "count", "countNums": "countNums", "maximum": "max", "minimum": "min", "product": "product", "stdDev": "stdDev", "stdDevP": "stdDevp", "sum": "sum", "variance": "var", "varP": "varp"}),]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    ConsolidateFunction = _coconut_type_alias('ConsolidateFunction', 'T.Annotated[T.Literal["average", "count", "countNums", "maximum", "minimum", "product", "stdDev", "stdDevP", "sum", "variance", "varP",], Codes({"average": "average", "count": "count", "countNums": "countNums", "maximum": "max", "minimum": "min", "product": "product", "stdDev": "stdDev", "stdDevP": "stdDevp", "sum": "sum", "variance": "var", "varP": "varp"}),]', _coconut.globals())  #21 (line in Coconut source)



class PivotFieldInfo(_coconut.NamedTuple("PivotFieldInfo", [("name", '_coconut.typing.Optional[PivotFieldName]'), ("outline", 'bool'), ("sortType", 'FieldSortType'), ("hiddenItems", '_coconut.typing.Sequence[CellValue]')])):  #34 (line in Coconut source)
    """data PivotFieldInfo"""  #40 (line in Coconut source)


    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('name', 'outline', 'sortType', 'hiddenItems')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        name: _coconut.typing.Optional[PivotFieldName]  #34 (line in Coconut source)
        outline: bool  #34 (line in Coconut source)
        sortType: FieldSortType  #34 (line in Coconut source)
        hiddenItems: _coconut.typing.Sequence[CellValue]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, outline, sortType, hiddenItems,) = _coconut.data_field_getters(4)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    def __new__(cls,  #34 (line in Coconut source)
        name: _coconut.typing.Optional[PivotFieldName],  #35 (line in Coconut source)
        outline: bool=True,  #36 (line in Coconut source)
        sortType: FieldSortType="manual",  #37 (line in Coconut source)
        hiddenItems: _coconut.typing.Sequence[CellValue]=NONE):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, outline, sortType, hiddenItems))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #34 (line in Coconut source)
        _field_defaults = {"outline": __new__.__defaults__[0], "sortType": __new__.__defaults__[1], "hiddenItems": __new__.__defaults__[2]}  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'outline', 'sortType', 'hiddenItems'))  #34 (line in Coconut source)

class _coconut_union_PositionedField(_coconut.union_base):  #43 (line in Coconut source)
    """
    data PositionedField = DataPosition | FieldPosition PivotFieldName
    -- DataPosition is where the names of the dataFields are, if there are several
    """  #47 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DataPosition], _coconut.typing.Type[FieldPosition]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PositionedField]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('DataPosition', 'FieldPosition')  #43 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_PositionedField = _coconut.class_named(_coconut_py_str('PositionedField'))(_coconut_union_PositionedField)  #43 (line in Coconut source)
class DataPosition(_coconut_union_PositionedField, _coconut.collections.namedtuple("DataPosition", ()), _coconut.union_variant):  #48 (line in Coconut source)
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

class FieldPosition(_coconut_union_PositionedField, _coconut.NamedTuple("FieldPosition", [("name", 'PivotFieldName')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('name',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        name: PivotFieldName  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #49 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    PositionedField: _coconut.typing.TypeAlias = DataPosition | FieldPosition  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union_PositionedField.__union_variants__ = (DataPosition, FieldPosition)  #43 (line in Coconut source)
    _coconut_union_PositionedField.__union__ = _coconut_union_PositionedField  #43 (line in Coconut source)
    PositionedField = _coconut_union_PositionedField  #43 (line in Coconut source)

class DataField(_coconut.NamedTuple("DataField", [("field", 'PivotFieldName'), ("name", 'str'), ("function", 'ConsolidateFunction')])):  #52 (line in Coconut source)
    """data DataField"""  #53 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('field', 'name', 'function')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        field: PivotFieldName  #52 (line in Coconut source)
        name: str  #52 (line in Coconut source)
        function: ConsolidateFunction  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field, name, function,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    def __new__(cls, field: PivotFieldName, name: str, function: ConsolidateFunction="sum"):  #52 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (field, name, function))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #52 (line in Coconut source)
        _field_defaults = {"function": __new__.__defaults__[0]}  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field', 'name', 'function'))  #52 (line in Coconut source)

class PivotTable(_coconut.NamedTuple("PivotTable", [("name", 'str'), ("srcSheet", 'str'), ("srcRef", 'Range'), ("location", 'CellRef'), ("fields", '_coconut.typing.Sequence[PivotFieldInfo]'), ("rowFields", '_coconut.typing.Sequence[PositionedField]'), ("columnFields", '_coconut.typing.Sequence[PositionedField]'), ("dataFields", '_coconut.typing.Sequence[DataField]'), ("dataCaption", 'str'), ("rowGrandTotals", 'bool'), ("columnGrandTotals", 'bool'), ("outline", 'bool'), ("outlineData", 'bool')])):  #56 (line in Coconut source)
    """data PivotTable"""  #71 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('name', 'srcSheet', 'srcRef', 'location', 'fields', 'rowFields', 'columnFields', 'dataFields', 'dataCaption', 'rowGrandTotals', 'columnGrandTotals', 'outline', 'outlineData')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        name: str  #56 (line in Coconut source)
        srcSheet: str  #56 (line in Coconut source)
        srcRef: Range  #56 (line in Coconut source)
        location: CellRef  #56 (line in Coconut source)
        fields: _coconut.typing.Sequence[PivotFieldInfo]  #56 (line in Coconut source)
        rowFields: _coconut.typing.Sequence[PositionedField]  #56 (line in Coconut source)
        columnFields: _coconut.typing.Sequence[PositionedField]  #56 (line in Coconut source)
        dataFields: _coconut.typing.Sequence[DataField]  #56 (line in Coconut source)
        dataCaption: str  #56 (line in Coconut source)
        rowGrandTotals: bool  #56 (line in Coconut source)
        columnGrandTotals: bool  #56 (line in Coconut source)
        outline: bool  #56 (line in Coconut source)
        outlineData: bool  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, srcSheet, srcRef, location, fields, rowFields, columnFields, dataFields, dataCaption, rowGrandTotals, columnGrandTotals, outline, outlineData,) = _coconut.data_field_getters(13)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls,  #56 (line in Coconut source)
        name: str,  #57 (line in Coconut source)
        srcSheet: str,  #58 (line in Coconut source)
        srcRef: Range,  #59 (line in Coconut source)
        location: CellRef,  #60 (line in Coconut source)
        fields: _coconut.typing.Sequence[PivotFieldInfo],  #61 (line in Coconut source)
        rowFields: _coconut.typing.Sequence[PositionedField]=NONE,  #62 (line in Coconut source)
        columnFields: _coconut.typing.Sequence[PositionedField]=NONE,  #63 (line in Coconut source)
        dataFields: _coconut.typing.Sequence[DataField]=NONE,  #64 (line in Coconut source)
        dataCaption: str="Values",  #65 (line in Coconut source)
        rowGrandTotals: bool=True,  #66 (line in Coconut source)
        columnGrandTotals: bool=True,  #67 (line in Coconut source)
        outline: bool=False,  #68 (line in Coconut source)
        outlineData: bool=False):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, srcSheet, srcRef, location, fields, rowFields, columnFields, dataFields, dataCaption, rowGrandTotals, columnGrandTotals, outline, outlineData))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0], 6: __new__.__defaults__[1], 7: __new__.__defaults__[2], 8: __new__.__defaults__[3], 9: __new__.__defaults__[4], 10: __new__.__defaults__[5], 11: __new__.__defaults__[6], 12: __new__.__defaults__[7]}  #56 (line in Coconut source)
        _field_defaults = {"rowFields": __new__.__defaults__[0], "columnFields": __new__.__defaults__[1], "dataFields": __new__.__defaults__[2], "dataCaption": __new__.__defaults__[3], "rowGrandTotals": __new__.__defaults__[4], "columnGrandTotals": __new__.__defaults__[5], "outline": __new__.__defaults__[6], "outlineData": __new__.__defaults__[7]}  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'srcSheet', 'srcRef', 'location', 'fields', 'rowFields', 'columnFields', 'dataFields', 'dataCaption', 'rowGrandTotals', 'columnGrandTotals', 'outline', 'outlineData'))  #56 (line in Coconut source)

__all__ = [  #74 (line in Coconut source)
    "FieldSortType",  #75 (line in Coconut source)
    "PivotFieldName",  #76 (line in Coconut source)
    "ConsolidateFunction",  #77 (line in Coconut source)
    "PivotFieldInfo",  #78 (line in Coconut source)
    "PositionedField",  #79 (line in Coconut source)
    "DataPosition",  #80 (line in Coconut source)
    "FieldPosition",  #81 (line in Coconut source)
    "DataField",  #82 (line in Coconut source)
    "PivotTable"]  #83 (line in Coconut source)
