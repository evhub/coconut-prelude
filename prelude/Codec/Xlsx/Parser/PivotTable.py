#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31288dc7

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Parser/PivotTable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Reading pivot tables, and the caches of what they're made from.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.Codec.Xlsx.Types import CellDouble  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellText  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellValue  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ConsolidateFunction  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import DataField  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import DataPosition  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import FieldPosition  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import FieldSortType  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import PivotFieldInfo  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import PivotTable  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types import PositionedField  #7 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Invalid  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import child  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import children  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import is_named  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element_or  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import understood  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.PivotTable import CacheField  #14 (line in Coconut source)


class Cache(_coconut.NamedTuple("Cache", [("sheet", 'str'), ("ref", 'str'), ("fields", '_coconut.typing.Sequence[CacheField]')])):  #17 (line in Coconut source)
    """Where a pivot table's data is from, and the values of its fields."""  #18 (line in Coconut source)


    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('sheet', 'ref', 'fields')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        sheet: str  #17 (line in Coconut source)
        ref: str  #17 (line in Coconut source)
        fields: _coconut.typing.Sequence[CacheField]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sheet, ref, fields,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sheet', 'ref', 'fields'))  #17 (line in Coconut source)

@_coconut_tco  #21 (line in Coconut source)
def _item(element: Element) -> CellValue:  #21 (line in Coconut source)
    if (is_named)(element, "s"):  #22 (line in Coconut source)
        return _coconut_tail_call_of(CellText)(in_element(element, "v", str))  #23 (line in Coconut source)
    if (is_named)(element, "n"):  #24 (line in Coconut source)
        return _coconut_tail_call_of(CellDouble)(in_element(element, "v", float))  #25 (line in Coconut source)
    raise Invalid("not an item that's understood")  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #21 (line in Coconut source)


def cache_from(element: Element, records: _coconut.typing.Optional[Element]) -> Cache:  #29 (line in Coconut source)
    """A cache, with the values that are only in its records."""  #30 (line in Coconut source)
    sources = children(element, "cacheSource", "worksheetSource")  #31 (line in Coconut source)
    if not sources:  #32 (line in Coconut source)
        raise Invalid("a pivot table that isn't from a sheet")  #33 (line in Coconut source)
    rows = [list(row) for row in ([] if records is None else children(records, "r"))]  #34 (line in Coconut source)

    @_coconut_tco  #36 (line in Coconut source)
    def field(n: int, el: Element) -> CacheField:  #36 (line in Coconut source)
        _coconut_where_shared_0 = understood(_item, [  #40 (line in Coconut source)
            item for items in children(el, "sharedItems") for item in items])  #41 (line in Coconut source)

        return _coconut_tail_call_of(CacheField)(in_element(el, "name", str), _coconut_where_shared_0 if _coconut_where_shared_0 else list(dict.fromkeys(  #37 (line in Coconut source)
            understood(_item, [row[n] for row in rows if n < len(row)]))))  #38 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(field, None, lambda: {"int": lambda: int, "Element": lambda: Element, "CacheField": lambda: CacheField})  #36 (line in Coconut source)


    return Cache(  #44 (line in Coconut source)
        in_element(sources[0], "sheet", str),  #45 (line in Coconut source)
        in_element(sources[0], "ref", str), [  #46 (line in Coconut source)
            field(n, el)  #48 (line in Coconut source)
            for n, el in enumerate(children(element, "cacheFields", "cacheField"))])  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cache_from)  #29 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def pivot_table_from(caches: T.Mapping[int, Cache], element: Element) -> PivotTable:  #54 (line in Coconut source)
    """
    parsePivotTable :: (CacheId -> Maybe (Text, Range, [CacheField])) -> ByteString -> Maybe PivotTable
    """  #57 (line in Coconut source)
    cache = caches.get(in_element(element, "cacheId", int))  #58 (line in Coconut source)
    location = child(element, "location")  #59 (line in Coconut source)
    if cache is None or location is None:  #60 (line in Coconut source)
        raise Invalid("no source" if cache is None else "no location")  #61 (line in Coconut source)

    def name_of(el: Element, attribute: str) -> str:  #63 (line in Coconut source)
        n = in_element(el, attribute, int)  #64 (line in Coconut source)
        if not 0 <= n < len(cache.fields):  #65 (line in Coconut source)
            raise Invalid(f"no field {n}")  #66 (line in Coconut source)
        return cache.fields[n].name  #67 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(name_of, None, lambda: {"Element": lambda: Element, "str": lambda: str})  #63 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def position(el: Element) -> PositionedField:  #69 (line in Coconut source)
        if in_element(el, "x", int) == -2:  #71 (line in Coconut source)
            return _coconut_tail_call_of(DataPosition)()  #70 (line in Coconut source)
        return _coconut_tail_call_of(FieldPosition)(name_of(el, "x"))  #72 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(position, None, lambda: {"Element": lambda: Element, "PositionedField": lambda: PositionedField})  #69 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def field(n: int, el: Element) -> PivotFieldInfo:  #75 (line in Coconut source)
        source = cache.fields[n] if n < len(cache.fields) else None  #76 (line in Coconut source)
        hidden = [  #77 (line in Coconut source)
            in_element(item, "x", int) for item in children(el, "items", "item")  #78 (line in Coconut source)
            if in_element_or(item, "h", bool, False)]  #79 (line in Coconut source)
        return _coconut_tail_call_of(PivotFieldInfo)(  #81 (line in Coconut source)
            None if source is None else source.name,  #82 (line in Coconut source)
            in_element_or(el, "outline", bool, True),  #83 (line in Coconut source)
            in_element_or(el, "sortType", FieldSortType, "manual"),  #84 (line in Coconut source)
            [] if source is None else [  #85 (line in Coconut source)
                x for i, x in enumerate(source.items) if i in hidden])  #86 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(field, None, lambda: {"int": lambda: int, "Element": lambda: Element, "PivotFieldInfo": lambda: PivotFieldInfo})  #75 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def data_field(el: Element) -> DataField:  #90 (line in Coconut source)
        return _coconut_tail_call_of(DataField)(  #90 (line in Coconut source)
            name_of(el, "fld"),  #91 (line in Coconut source)
            in_element_or(el, "name", str, ""),  #92 (line in Coconut source)
            in_element_or(el, "subtotal", ConsolidateFunction, "sum"))  #93 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(data_field, None, lambda: {"Element": lambda: Element, "DataField": lambda: DataField})  #90 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def flag(name: str, default: bool) -> bool:  #96 (line in Coconut source)
        return _coconut_tail_call_of(in_element_or)(element, name, bool, default)  #97 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #96 (line in Coconut source)


    return _coconut_tail_call_of(PivotTable)(  #99 (line in Coconut source)
        name=in_element(element, "name", str),  #100 (line in Coconut source)
        srcSheet=cache.sheet,  #101 (line in Coconut source)
        srcRef=cache.ref,  #102 (line in Coconut source)
        location=in_element(location, "ref", str),  #103 (line in Coconut source)
        fields=[  #104 (line in Coconut source)
            field(n, el)  #105 (line in Coconut source)
            for n, el in enumerate(children(element, "pivotFields", "pivotField"))],  #106 (line in Coconut source)
        rowFields=understood(position, children(element, "rowFields", "field")),  #108 (line in Coconut source)
        columnFields=understood(position, children(element, "colFields", "field")),  #109 (line in Coconut source)
        dataFields=understood(data_field, children(element, "dataFields", "dataField")),  #110 (line in Coconut source)
        dataCaption=in_element(element, "dataCaption", str),  #111 (line in Coconut source)
        rowGrandTotals=flag("rowGrandTotals", True),  #112 (line in Coconut source)
        columnGrandTotals=flag("colGrandTotals", True),  #113 (line in Coconut source)
        outline=flag("outline", False),  #114 (line in Coconut source)
        outlineData=flag("outlineData", False))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pivot_table_from)  #54 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "Cache",  #120 (line in Coconut source)
    "cache_from",  #121 (line in Coconut source)
    "pivot_table_from"]  #122 (line in Coconut source)
