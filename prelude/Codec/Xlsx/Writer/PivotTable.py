#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3b5d701d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Writer/PivotTable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The files of a pivot table: the table itself, and a cache of what it's made
from, which has the different values of each field, and then, for each row of
the source, their positions in those.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.Codec.Xlsx.Types import CellDouble  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellMap  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellText  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellValue  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ConsolidateFunction  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import DataPosition  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import FieldPosition  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import PivotFieldInfo  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import PivotTable  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import PositionedField  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types import fromRange  #9 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import codes_of  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import document  #22 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import tag  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)


class CacheField(_coconut.NamedTuple("CacheField", [("name", 'str'), ("items", '_coconut.typing.Sequence[CellValue]')])):  #26 (line in Coconut source)
    """A field of the source, and its values, each of them once."""  #27 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('name', 'items')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        name: str  #26 (line in Coconut source)
        items: _coconut.typing.Sequence[CellValue]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, items,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'items'))  #26 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def _item(x: _coconut.typing.Optional[CellValue]) -> str:  #30 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, CellText, 'CellText', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CellDouble, 'CellDouble', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
        if x is None:  #32 (line in Coconut source)
            return tag("m", {})  #32 (line in Coconut source)
        if _coconut.isinstance(x, CellText):  #33 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(CellText)(x))[0]  #33 (line in Coconut source)
            return tag("s", {"v": s})  #33 (line in Coconut source)
        if _coconut.isinstance(x, CellDouble):  #34 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(CellDouble)(x))[0]  #34 (line in Coconut source)
            return tag("n", {"v": n})  #34 (line in Coconut source)
        return error(f"Unsupported value for pivot tables: {x}")  #35 (line in Coconut source)


else:  #30 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Optional[CellValue]', "return": 'str'})  #30 (line in Coconut source)
    def _item(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #30 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
        if not _coconut_match_check_0:  #32 (line in Coconut source)
            if _coconut_match_args_len == 1:  #32 (line in Coconut source)
                if _coconut_match_args[0] is None:  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)

                return _coconut_tail_call_of(tag)("m", {})  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            if _coconut_match_args_len == 1:  #33 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #33 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CellText if TYPE_CHECKING or _coconut_type(CellText) is _coconut_type else _coconut_checkable(CellText)):  #33 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, CellText, 'CellText', 1)  # type: _coconut_matched_fields  #33 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #33 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1[0]  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #33 (line in Coconut source)
                        _coconut_match_check_0 = None  #33 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, CellText, 'CellText', 1, ())  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                s = _coconut_match_set_name_s  #33 (line in Coconut source)

                return _coconut_tail_call_of(tag)("s", {"v": s})  #33 (line in Coconut source)

        if not _coconut_match_check_0:  #34 (line in Coconut source)
            if _coconut_match_args_len == 1:  #34 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #34 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, CellDouble if TYPE_CHECKING or _coconut_type(CellDouble) is _coconut_type else _coconut_checkable(CellDouble)):  #34 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CellDouble, 'CellDouble', 1)  # type: _coconut_matched_fields  #34 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #34 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #34 (line in Coconut source)
                        _coconut_match_check_0 = None  #34 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, CellDouble, 'CellDouble', 1, ())  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                n = _coconut_match_set_name_n  #34 (line in Coconut source)

                return _coconut_tail_call_of(tag)("n", {"v": n})  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Unsupported value for pivot tables: {x}")  #35 (line in Coconut source)



        if not _coconut_match_check_0:  #30 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _item', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #30 (line in Coconut source)




@_coconut_tco  #38 (line in Coconut source)
def _source(  #38 (line in Coconut source)
    cells: CellMap,  #39 (line in Coconut source)
    table: PivotTable) -> (  #40 (line in Coconut source)
    _coconut.typing.Tuple[T.List[str], T.List[T.List[_coconut.typing.Optional[CellValue]]]]):  #41 (line in Coconut source)
    """The names in the source's first row, and what's in the others."""  #42 (line in Coconut source)
    found = fromRange(table.srcRef)  #43 (line in Coconut source)
    if not (isinstance)(found, Just):  #44 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"Invalid srcRef of pivot table: {table.srcRef}")  #45 (line in Coconut source)
    (top, left), (bottom, right) = found.x  #46 (line in Coconut source)

    def value_at(row: int, column: int) -> _coconut.typing.Optional[CellValue]:  #48 (line in Coconut source)
        _coconut_where_cell_0 = cells.get((row, column))  #50 (line in Coconut source)

        return None if _coconut_where_cell_0 is None else _coconut_where_cell_0.value  #49 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(value_at, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "CellValue": lambda: CellValue})  #48 (line in Coconut source)


    columns = [  #52 (line in Coconut source)
        (name.text, column) for column in range(left, right + 1)  #53 (line in Coconut source)
        for name in (value_at(top, column),) if (isinstance)(name, CellText)]  #54 (line in Coconut source)
    return (  #56 (line in Coconut source)
        [name for name, _ in columns], [  #57 (line in Coconut source)
            [value_at(row, column) for _, column in columns]  #59 (line in Coconut source)
            for row in range(top + 1, bottom + 1)])  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_source)  #38 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _cache(  #65 (line in Coconut source)
    cells: CellMap,  #66 (line in Coconut source)
    table: PivotTable) -> (  #67 (line in Coconut source)
    _coconut.typing.Tuple[T.List[CacheField], T.List[T.List[_coconut.typing.Optional[CellValue]]]]):  #68 (line in Coconut source)
    """The table's fields, and their values in each row."""  #69 (line in Coconut source)
    names, rows = _source(cells, table)  #70 (line in Coconut source)
    wanted = [field.name for field in table.fields if field.name is not None]  #71 (line in Coconut source)
    missing = [name for name in wanted if name not in names]  #72 (line in Coconut source)
    if missing:  #73 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"There's no field {missing[0]} in the source of the pivot table")  #74 (line in Coconut source)
    records = [[row[names.index(name)] for name in wanted] for row in rows]  #75 (line in Coconut source)
    columns = zip(*records) if records else [(),] * len(wanted)  #76 (line in Coconut source)
    return ([  #77 (line in Coconut source)
            CacheField(name, list(dict.fromkeys((x for x in column if x is not None))))  #79 (line in Coconut source)
            for name, column in zip(wanted, columns)],  #80 (line in Coconut source)
        records)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cache)  #65 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _cache_field(field: CacheField, column: _coconut.typing.Sequence[_coconut.typing.Optional[CellValue]]) -> str:  #86 (line in Coconut source)
    has_numbers = any(((isinstance)(x, CellDouble) for x in field.items))  #87 (line in Coconut source)
    has_strings = any(((isinstance)(x, CellText) for x in field.items))  #88 (line in Coconut source)
    has_blanks = None in column  #89 (line in Coconut source)
    _coconut_where_items_0 = [_item(x) for x in (*field.items, *([None,] if has_blanks else []))]  #106 (line in Coconut source)


    return _coconut_tail_call_of(tag)(  #90 (line in Coconut source)
        "cacheField",  #91 (line in Coconut source)
        {"name": field.name},  #92 (line in Coconut source)
        tag(  #93 (line in Coconut source)
            "sharedItems", {  #94 (line in Coconut source)
                "containsBlank": has_blanks or None,  #96 (line in Coconut source)
                "containsSemiMixedTypes": None if has_strings or has_blanks else False,  #97 (line in Coconut source)
                "containsString": None if has_strings else False,  #98 (line in Coconut source)
                "containsNumber": has_numbers or None,  #99 (line in Coconut source)
                "containsMixedTypes": has_numbers and has_strings or None,  #100 (line in Coconut source)
                "count": len(_coconut_where_items_0)}, *_coconut_where_items_0))  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cache_field)  #86 (line in Coconut source)


class PivotTableFiles(_coconut.NamedTuple("PivotTableFiles", [("table", 'bytes'), ("cacheDefinition", 'bytes'), ("cacheRecords", 'bytes')])):  #109 (line in Coconut source)
    """data PivotTableFiles"""  #110 (line in Coconut source)


    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('table', 'cacheDefinition', 'cacheRecords')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        table: bytes  #109 (line in Coconut source)
        cacheDefinition: bytes  #109 (line in Coconut source)
        cacheRecords: bytes  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (table, cacheDefinition, cacheRecords,) = _coconut.data_field_getters(3)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('table', 'cacheDefinition', 'cacheRecords'))  #109 (line in Coconut source)

def renderPivotTableFiles(cells: CellMap, i: int, table: PivotTable) -> PivotTableFiles:  #113 (line in Coconut source)
    """
    renderPivotTableFiles :: CellMap -> Int -> PivotTable -> PivotTableFiles
    -- given the cells of the sheet that it's from, and a number for its cache
    """  #117 (line in Coconut source)
    fields, records = _cache(cells, table)  #118 (line in Coconut source)
    return PivotTableFiles(  #119 (line in Coconut source)
        _table_document(i, fields, table),  #120 (line in Coconut source)
        document(  #121 (line in Coconut source)
            "= r",  #122 (line in Coconut source)
            "pivotCacheDefinition", {  #123 (line in Coconut source)
                "r:id": "rId1", "invalid": True, "refreshOnLoad": True,  #125 (line in Coconut source)
                "recordCount": len(records)},  #126 (line in Coconut source)
            tag(  #128 (line in Coconut source)
                "cacheSource",  #129 (line in Coconut source)
                {"type": "worksheet"},  #130 (line in Coconut source)
                tag("worksheetSource", {"ref": table.srcRef, "sheet": table.srcSheet})),  #131 (line in Coconut source)
            tag(  #133 (line in Coconut source)
                "cacheFields",  #134 (line in Coconut source)
                {"count": len(fields)}, *[  #135 (line in Coconut source)
                    _cache_field(field, [record[n] for record in records])  #137 (line in Coconut source)
                    for n, field in enumerate(fields)])),  #138 (line in Coconut source)
        document(  #142 (line in Coconut source)
            "= r",  #143 (line in Coconut source)
            "pivotCacheRecords",  #144 (line in Coconut source)
            {"count": len(records)}, *[  #145 (line in Coconut source)
                tag(  #147 (line in Coconut source)
                    "r", {}, *[  #148 (line in Coconut source)
                        tag("x", {  #151 (line in Coconut source)
                            "v": len(field.items) if x is None else field.items.index(x)})  #152 (line in Coconut source)
                        for x, field in zip(record, fields)])  #154 (line in Coconut source)
                for record in records]))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPivotTableFiles)  #113 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _table_document(i: int, cached: T.List[CacheField], table: PivotTable) -> bytes:  #163 (line in Coconut source)
    positions = {field.name: n for n, field in enumerate(cached)}  #164 (line in Coconut source)
    items = {field.name: field.items for field in cached}  #165 (line in Coconut source)

    @_coconut_tco  #167 (line in Coconut source)
    def position(field: str) -> int:  #167 (line in Coconut source)
        if field in positions:  #169 (line in Coconut source)
            return positions[field]  #168 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"The pivot table has no field {field}")  #170 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(position, None, lambda: {"str": lambda: str, "int": lambda: int})  #167 (line in Coconut source)


    @_coconut_tco  #173 (line in Coconut source)
    def field_position(field: PositionedField) -> str:  #173 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #174 (line in Coconut source)
            "field",  #175 (line in Coconut source)
            {"x": position(field.name) if (isinstance)(field, FieldPosition) else -2})  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_position, None, lambda: {"PositionedField": lambda: PositionedField, "str": lambda: str})  #173 (line in Coconut source)


    @_coconut_tco  #179 (line in Coconut source)
    def listed(name: str, elements: T.List[str]) -> str:  #179 (line in Coconut source)
        if elements:  #180 (line in Coconut source)
            return _coconut_tail_call_of(tag)(name, {"count": len(elements)}, *elements)  #180 (line in Coconut source)
        return ""  #180 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(listed, None, lambda: {"str": lambda: str, "T": lambda: T})  #179 (line in Coconut source)


    @_coconut_tco  #182 (line in Coconut source)
    def field_element(field: PivotFieldInfo) -> str:  #182 (line in Coconut source)
        axis = (  #183 (line in Coconut source)
            None if field.name is None  #184 (line in Coconut source)
            else "axisRow" if FieldPosition(field.name) in table.rowFields  #185 (line in Coconut source)
            else "axisCol" if FieldPosition(field.name) in table.columnFields  #186 (line in Coconut source)
            else None)  #187 (line in Coconut source)
        is_data = any((x.field == field.name for x in table.dataFields))  #189 (line in Coconut source)
        return _coconut_tail_call_of(tag)(  #190 (line in Coconut source)
            "pivotField", {  #191 (line in Coconut source)
                "name": field.name,  #193 (line in Coconut source)
                "axis": axis,  #194 (line in Coconut source)
                "dataField": is_data or None,  #195 (line in Coconut source)
                "showAll": False,  #196 (line in Coconut source)
                "outline": None if field.outline else False,  #197 (line in Coconut source)
                "sortType": None if field.sortType == "manual" else field.sortType},  #198 (line in Coconut source)
            "" if axis is None else listed(  #200 (line in Coconut source)
                "items", [  #201 (line in Coconut source)
                    tag("item", {"x": n, "h": x in field.hiddenItems or None})  #203 (line in Coconut source)
                    for n, x in enumerate(items[T.cast(str, field.name)])  #204 (line in Coconut source)
                ] + [tag("item", {"t": "default"}),]))  #205 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(field_element, None, lambda: {"PivotFieldInfo": lambda: PivotFieldInfo, "str": lambda: str})  #182 (line in Coconut source)


    several = len(table.dataFields) > 1  #209 (line in Coconut source)
    return _coconut_tail_call_of(document)(  #210 (line in Coconut source)
        "=",  #211 (line in Coconut source)
        "pivotTableDefinition", {  #212 (line in Coconut source)
            "name": table.name,  #214 (line in Coconut source)
            "cacheId": i,  #215 (line in Coconut source)
            "dataOnRows": DataPosition() in table.rowFields or None,  #216 (line in Coconut source)
            "dataCaption": table.dataCaption,  #217 (line in Coconut source)
            "rowGrandTotals": None if table.rowGrandTotals else False,  #218 (line in Coconut source)
            "colGrandTotals": None if table.columnGrandTotals else False,  #219 (line in Coconut source)
            "outline": table.outline or None,  #220 (line in Coconut source)
            "outlineData": table.outlineData or None},  #221 (line in Coconut source)
        tag(  #223 (line in Coconut source)
            "location", {  #224 (line in Coconut source)
                "ref": table.location,  #226 (line in Coconut source)
                "firstHeaderRow": 1,  #227 (line in Coconut source)
                "firstDataRow": 2,  #228 (line in Coconut source)
                "firstDataCol": 1}),  #229 (line in Coconut source)
        listed("pivotFields", list(map(field_element, table.fields))),  #232 (line in Coconut source)
        listed("rowFields", [  #233 (line in Coconut source)
            field_position(x) for x in table.rowFields if several or x != DataPosition()]),  #234 (line in Coconut source)
        listed("colFields", list(map(field_position, table.columnFields))),  #236 (line in Coconut source)
        listed("dataFields", [  #237 (line in Coconut source)
            tag("dataField", {  #238 (line in Coconut source)
                "name": x.name,  #239 (line in Coconut source)
                "fld": position(x.field),  #240 (line in Coconut source)
                "subtotal": None if x.function == "sum" else codes_of(  #241 (line in Coconut source)
                    ConsolidateFunction  #242 (line in Coconut source)
                )[x.function]})  #243 (line in Coconut source)
            for x in table.dataFields]))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_document)  #163 (line in Coconut source)


__all__ = [  #250 (line in Coconut source)
    "CacheField",  #251 (line in Coconut source)
    "PivotTableFiles",  #252 (line in Coconut source)
    "renderPivotTableFiles"]  #253 (line in Coconut source)
