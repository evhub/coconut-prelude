#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x24d3d419

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Types/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.Common (the xlsx package): places in a sheet, the values of
cells, and dates, which are numbers in a spreadsheet.

A place is a pair of its row and its column, which both start with 1, and a
CellRef is how it's written: singleCellRef((2, 3)) is "C2", and mkRange((2, 3),
(4, 5)) is "C2:E4". In this package, what's only some text in Haskell (CellRef,
Range, Formula, ...) is a str, and types whose constructors are names in the
file are those names: "thin" is Haskell's LineStyleThin, and "#N/A" its ErrorNA.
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



import re as _re  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.RichText import RichTextRun  #17 (line in Coconut source)
from prelude.Data.Time import Day  #18 (line in Coconut source)
from prelude.Data.Time import UTCTime  #18 (line in Coconut source)
from prelude.Data.Time import addDays  #18 (line in Coconut source)
from prelude.Data.Time import diffDays  #18 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #18 (line in Coconut source)
from prelude.Data.Time import picosecondsToDiffTime  #18 (line in Coconut source)

#: newtype RowIndex = RowIndex { unRowIndex :: Int }
if TYPE_CHECKING:  #23 (line in Coconut source)
    RowIndex = _coconut.TypeAliasType("RowIndex", 'int')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    RowIndex = _coconut_type_alias('RowIndex', 'int', _coconut.globals())  #23 (line in Coconut source)

#: newtype ColumnIndex = ColumnIndex { unColumnIndex :: Int }
if TYPE_CHECKING:  #25 (line in Coconut source)
    ColumnIndex = _coconut.TypeAliasType("ColumnIndex", 'int')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    ColumnIndex = _coconut_type_alias('ColumnIndex', 'int', _coconut.globals())  #25 (line in Coconut source)

#: newtype CellRef = CellRef { unCellRef :: Text }
if TYPE_CHECKING:  #27 (line in Coconut source)
    CellRef = _coconut.TypeAliasType("CellRef", 'str')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    CellRef = _coconut_type_alias('CellRef', 'str', _coconut.globals())  #27 (line in Coconut source)

#: type Range = CellRef
if TYPE_CHECKING:  #29 (line in Coconut source)
    Range = _coconut.TypeAliasType("Range", 'str')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Range = _coconut_type_alias('Range', 'str', _coconut.globals())  #29 (line in Coconut source)

#: newtype SqRef = SqRef [CellRef]
if TYPE_CHECKING:  #31 (line in Coconut source)
    SqRef = _coconut.TypeAliasType("SqRef", 'T.Tuple[CellRef, ...]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    SqRef = _coconut_type_alias('SqRef', 'T.Tuple[CellRef, ...]', _coconut.globals())  #31 (line in Coconut source)

#: newtype Formula = Formula { unFormula :: Text }
if TYPE_CHECKING:  #33 (line in Coconut source)
    Formula = _coconut.TypeAliasType("Formula", 'str')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Formula = _coconut_type_alias('Formula', 'str', _coconut.globals())  #33 (line in Coconut source)



@deriving(Ord)  #36 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RowCoord'))  #37 (line in Coconut source)
class _coconut_union_RowCoord(_coconut.union_base):  #37 (line in Coconut source)
    """
    data RowCoord = RowAbs RowIndex | RowRel RowIndex
    -- whether it stays the same (with a $) when a formula is copied somewhere else
    """  #41 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RowAbs], _coconut.typing.Type[RowRel]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RowCoord]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('RowAbs', 'RowRel')  #37 (line in Coconut source)
class RowAbs(_coconut_union_RowCoord, _coconut.NamedTuple("RowAbs", [("index", 'int')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('index',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        index: int  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #42 (line in Coconut source)
class RowRel(_coconut_union_RowCoord, _coconut.NamedTuple("RowRel", [("index", 'int')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('index',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        index: int  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #43 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    RowCoord: _coconut.typing.TypeAlias = RowAbs | RowRel  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_RowCoord.__union_variants__ = (RowAbs, RowRel)  #37 (line in Coconut source)
    _coconut_union_RowCoord.__union__ = _coconut_union_RowCoord  #37 (line in Coconut source)
    RowCoord = _coconut_union_RowCoord  #37 (line in Coconut source)

@deriving(Ord)  #46 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ColumnCoord'))  #47 (line in Coconut source)
class _coconut_union_ColumnCoord(_coconut.union_base):  #47 (line in Coconut source)
    """
    data ColumnCoord = ColumnAbs ColumnIndex | ColumnRel ColumnIndex
    """  #50 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ColumnAbs], _coconut.typing.Type[ColumnRel]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColumnCoord]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('ColumnAbs', 'ColumnRel')  #47 (line in Coconut source)
class ColumnAbs(_coconut_union_ColumnCoord, _coconut.NamedTuple("ColumnAbs", [("index", 'int')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('index',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        index: int  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #51 (line in Coconut source)
class ColumnRel(_coconut_union_ColumnCoord, _coconut.NamedTuple("ColumnRel", [("index", 'int')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('index',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        index: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #52 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    ColumnCoord: _coconut.typing.TypeAlias = ColumnAbs | ColumnRel  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_ColumnCoord.__union_variants__ = (ColumnAbs, ColumnRel)  #47 (line in Coconut source)
    _coconut_union_ColumnCoord.__union__ = _coconut_union_ColumnCoord  #47 (line in Coconut source)
    ColumnCoord = _coconut_union_ColumnCoord  #47 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    CellCoord = _coconut.TypeAliasType("CellCoord", '(_coconut.typing.Tuple[RowCoord, ColumnCoord])')  # type: _coconut.typing.TypeAlias  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    CellCoord = _coconut_type_alias('CellCoord', '(_coconut.typing.Tuple[RowCoord, ColumnCoord])', _coconut.globals())  #55 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    RangeCoord = _coconut.TypeAliasType("RangeCoord", '(_coconut.typing.Tuple[CellCoord, CellCoord])')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    RangeCoord = _coconut_type_alias('RangeCoord', '(_coconut.typing.Tuple[CellCoord, CellCoord])', _coconut.globals())  #56 (line in Coconut source)


#: data ErrorType = ErrorDiv0 | ErrorNA | ...
if TYPE_CHECKING:  #59 (line in Coconut source)
    ErrorType = _coconut.TypeAliasType("ErrorType", 'T.Literal["#DIV/0!", "#N/A", "#NAME?", "#NULL!", "#NUM!", "#REF!", "#VALUE!"]')  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    ErrorType = _coconut_type_alias('ErrorType', 'T.Literal["#DIV/0!", "#N/A", "#NAME?", "#NULL!", "#NUM!", "#REF!", "#VALUE!"]', _coconut.globals())  #59 (line in Coconut source)



@deriving(Ord)  #64 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('CellValue'))  #65 (line in Coconut source)
class _coconut_union_CellValue(_coconut.union_base):  #65 (line in Coconut source)
    """
    data CellValue = CellText Text | CellDouble Double | CellBool Bool
                   | CellRich [RichTextRun] | CellError ErrorType
    """  #69 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[CellText], _coconut.typing.Type[CellDouble], _coconut.typing.Type[CellBool], _coconut.typing.Type[CellRich], _coconut.typing.Type[CellError]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CellValue]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('CellText', 'CellDouble', 'CellBool', 'CellRich', 'CellError')  #65 (line in Coconut source)
class CellText(_coconut_union_CellValue, _coconut.NamedTuple("CellText", [("text", 'str')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('text',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        text: str  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #70 (line in Coconut source)
class CellDouble(_coconut_union_CellValue, _coconut.NamedTuple("CellDouble", [("number", 'float')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('number',)  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        number: float  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #71 (line in Coconut source)
class CellBool(_coconut_union_CellValue, _coconut.NamedTuple("CellBool", [("value", 'bool')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('value',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        value: bool  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #72 (line in Coconut source)
class CellRich(_coconut_union_CellValue, _coconut.NamedTuple("CellRich", [("runs", '_coconut.typing.Sequence[RichTextRun]')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('runs',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        runs: _coconut.typing.Sequence[RichTextRun]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runs,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runs',))  #73 (line in Coconut source)
class CellError(_coconut_union_CellValue, _coconut.NamedTuple("CellError", [("error", 'ErrorType')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('error',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        error: ErrorType  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #74 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    CellValue: _coconut.typing.TypeAlias = CellText | CellDouble | CellBool | CellRich | CellError  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_CellValue.__union_variants__ = (CellText, CellDouble, CellBool, CellRich, CellError)  #65 (line in Coconut source)
    _coconut_union_CellValue.__union__ = _coconut_union_CellValue  #65 (line in Coconut source)
    CellValue = _coconut_union_CellValue  #65 (line in Coconut source)

class _coconut_union_DateBase(_coconut.union_base):  #77 (line in Coconut source)
    """
    data DateBase = DateBase1900 | DateBase1904
    -- the day that dates are counted from
    """  #81 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DateBase1900], _coconut.typing.Type[DateBase1904]], ...]]'  #77 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DateBase]]'  #77 (line in Coconut source)
    else:  #77 (line in Coconut source)
        _coconut_union_variants = ('DateBase1900', 'DateBase1904')  #77 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DateBase = _coconut.class_named(_coconut_py_str('DateBase'))(_coconut_union_DateBase)  #77 (line in Coconut source)
class DateBase1900(_coconut_union_DateBase, _coconut.collections.namedtuple("DateBase1900", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class DateBase1904(_coconut_union_DateBase, _coconut.collections.namedtuple("DateBase1904", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)



# Columns and rows:


if TYPE_CHECKING:  #77 (line in Coconut source)
    DateBase: _coconut.typing.TypeAlias = DateBase1900 | DateBase1904  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _coconut_union_DateBase.__union_variants__ = (DateBase1900, DateBase1904)  #77 (line in Coconut source)
    _coconut_union_DateBase.__union__ = _coconut_union_DateBase  #77 (line in Coconut source)
    DateBase = _coconut_union_DateBase  #77 (line in Coconut source)

def columnIndexToText(column: ColumnIndex) -> str:  #89 (line in Coconut source)
    """
    columnIndexToText :: ColumnIndex -> Text
    -- columnIndexToText(28) == "AB"
    """  #93 (line in Coconut source)
    return "" if column <= 0 else (  #94 (line in Coconut source)
        columnIndexToText((column - 1) // 26) + chr(ord("A") + (column - 1) % 26))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnIndexToText)  #89 (line in Coconut source)


def textToColumnIndex(name: str) -> ColumnIndex:  #99 (line in Coconut source)
    """
    textToColumnIndex :: Text -> ColumnIndex
    """  #102 (line in Coconut source)
    return reduce(lambda i, c: i * 26 + ord(c) - ord("A") + 1, name, 0)  #103 (line in Coconut source)


#: int2col :: ColumnIndex -> Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(textToColumnIndex)  #99 (line in Coconut source)


int2col = columnIndexToText  #107 (line in Coconut source)
#: col2int :: Text -> ColumnIndex
col2int = textToColumnIndex  #109 (line in Coconut source)


def rowIndexToText(row: RowIndex) -> str:  #112 (line in Coconut source)
    """
    rowIndexToText :: RowIndex -> Text
    """  #115 (line in Coconut source)
    return str(row)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowIndexToText)  #112 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def coord2col(coord: ColumnCoord) -> str:  #119 (line in Coconut source)
        """
    coord2col :: ColumnCoord -> Text
    """  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(coord, ColumnAbs) or _coconut.isinstance(coord, ColumnRel):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(coord)  #119 (line in Coconut source)
        if _coconut.isinstance(coord, ColumnAbs):  #124 (line in Coconut source)
            _coconut_case_i_0 = coord.index  #124 (line in Coconut source)
            return "$" + columnIndexToText(_coconut_case_i_0)  #124 (line in Coconut source)
        if _coconut.isinstance(coord, ColumnRel):  #125 (line in Coconut source)
            _coconut_case_i_1 = coord.index  #125 (line in Coconut source)
            return columnIndexToText(_coconut_case_i_1)  #125 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    @_coconut_match_params('1 coord', {"coord": 'ColumnCoord', "return": 'str'})  #119 (line in Coconut source)
    def coord2col(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    coord2col :: ColumnCoord -> Text
    """  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ColumnAbs):  #124 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ColumnAbs, 'ColumnAbs', 1)  #124 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_1[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                i = _coconut_match_set_name_i  #124 (line in Coconut source)

                return "$" + columnIndexToText(i)  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ColumnRel):  #125 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, ColumnRel, 'ColumnRel', 1)  #125 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_3[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)
                i = _coconut_match_set_name_i  #125 (line in Coconut source)

                return _coconut_tail_call_of(columnIndexToText)(i)  #125 (line in Coconut source)



        if _coconut_match_check_0 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def coord2col', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #128 (line in Coconut source)
    def coord2row(coord: RowCoord) -> str:  #128 (line in Coconut source)
        """
    coord2row :: RowCoord -> Text
    """  #128 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #128 (line in Coconut source)
            if _coconut.isinstance(coord, RowAbs) or _coconut.isinstance(coord, RowRel):  #128 (line in Coconut source)
                pass  #128 (line in Coconut source)
            else:  #128 (line in Coconut source)
                _coconut.match_must_be_total(coord)  #128 (line in Coconut source)
        if _coconut.isinstance(coord, RowAbs):  #133 (line in Coconut source)
            _coconut_case_i_2 = coord.index  #133 (line in Coconut source)
            return f"${_coconut_case_i_2}"  #133 (line in Coconut source)
        if _coconut.isinstance(coord, RowRel):  #134 (line in Coconut source)
            _coconut_case_i_3 = coord.index  #134 (line in Coconut source)
            return str(_coconut_case_i_3)  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    @_coconut_match_params('1 coord', {"coord": 'RowCoord', "return": 'str'})  #128 (line in Coconut source)
    def coord2row(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    coord2row :: RowCoord -> Text
    """  #128 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RowAbs):  #133 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, RowAbs, 'RowAbs', 1)  #133 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_5[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                i = _coconut_match_set_name_i  #133 (line in Coconut source)

                return f"${i}"  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, RowRel):  #134 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, RowRel, 'RowRel', 1)  #134 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_7[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                i = _coconut_match_set_name_i  #134 (line in Coconut source)

                return str(i)  #134 (line in Coconut source)



        if _coconut_match_check_1 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def coord2row', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




@_coconut_tco  #137 (line in Coconut source)
def col2coord(s: str) -> ColumnCoord:  #137 (line in Coconut source)
    """
    col2coord :: Text -> ColumnCoord
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of((ColumnAbs if s.startswith("$") else ColumnRel))(textToColumnIndex(s.lstrip("$")))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(col2coord)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def row2coord(s: str) -> RowCoord:  #144 (line in Coconut source)
    """
    row2coord :: Text -> RowCoord
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((RowAbs if s.startswith("$") else RowRel))(int(s.lstrip("$")))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row2coord)  #144 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #151 (line in Coconut source)

def mapBoth(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], pair: (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])) -> (_coconut.typing.Tuple[_coconut_typevar_B_0, _coconut_typevar_B_0]):  #151 (line in Coconut source)
    """
    mapBoth :: (a -> b) -> (a, a) -> (b, b)
    """  #154 (line in Coconut source)
    return (func(pair[0]), func(pair[1]))  #155 (line in Coconut source)


# Places:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapBoth)  #151 (line in Coconut source)


def singleCellRef(place: (_coconut.typing.Tuple[RowIndex, ColumnIndex])) -> CellRef:  #161 (line in Coconut source)
    """
    singleCellRef :: (RowIndex, ColumnIndex) -> CellRef
    """  #164 (line in Coconut source)
    return f"{columnIndexToText(place[1])}{place[0]}"  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleCellRef)  #161 (line in Coconut source)


def singleCellRef_(coord: CellCoord) -> CellRef:  #168 (line in Coconut source)
    """
    singleCellRef' :: CellCoord -> CellRef
    """  #171 (line in Coconut source)
    return coord2col(coord[1]) + coord2row(coord[0])  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleCellRef_)  #168 (line in Coconut source)


_PLACE = _re.compile(r"(\$?)([A-Z]+)(\$?)([0-9]+)")  #175 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _without_sheet(ref: str) -> Maybe[str]:  #178 (line in Coconut source)
    _coconut_where_parts_0 = ref.split("!")  #180 (line in Coconut source)


    if len(_coconut_where_parts_0) <= 2:  #179 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_parts_0[-1])  #179 (line in Coconut source)
    return nothing  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_sheet)  #178 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _coord(ref: str) -> Maybe[CellCoord]:  #183 (line in Coconut source)
    _coconut_where_found_0 = _PLACE.fullmatch(ref)  #188 (line in Coconut source)


    if _coconut_where_found_0 is None:  #184 (line in Coconut source)
        return nothing  #184 (line in Coconut source)
    return _coconut_tail_call_of(Just)((  #184 (line in Coconut source)
        (RowAbs if _coconut_where_found_0[3] else RowRel)(int(_coconut_where_found_0[4])),  #185 (line in Coconut source)
        (ColumnAbs if _coconut_where_found_0[1] else ColumnRel)(textToColumnIndex(_coconut_where_found_0[2]))))  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coord)  #183 (line in Coconut source)


def _place(coord: CellCoord) -> (_coconut.typing.Tuple[RowIndex, ColumnIndex]):  #191 (line in Coconut source)
    return (coord[0].index,  #192 (line in Coconut source)
        coord[1].index)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_place)  #191 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def fromSingleCellRef_(ref: CellRef) -> Maybe[CellCoord]:  #197 (line in Coconut source)
    """
    fromSingleCellRef' :: CellRef -> Maybe CellCoord
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_without_sheet(ref).__bind__)(_coord)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSingleCellRef_)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def fromSingleCellRef(ref: CellRef) -> Maybe[(_coconut.typing.Tuple[RowIndex, ColumnIndex])]:  #204 (line in Coconut source)
    """
    fromSingleCellRef :: CellRef -> Maybe (RowIndex, ColumnIndex)
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(fromSingleCellRef_(ref).__fmap__)(_place)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSingleCellRef)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def fromSingleCellRefNoting(ref: CellRef) -> (_coconut.typing.Tuple[RowIndex, ColumnIndex]):  #211 (line in Coconut source)
    """
    fromSingleCellRefNoting :: CellRef -> (RowIndex, ColumnIndex)
    -- an error if it isn't one
    """  #215 (line in Coconut source)
    _coconut_where_found_1 = fromSingleCellRef(ref)  #217 (line in Coconut source)


    if (isinstance)(_coconut_where_found_1, Just):  #216 (line in Coconut source)
        return _coconut_where_found_1.x  #216 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Bad cell reference '{ref}'")  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSingleCellRefNoting)  #211 (line in Coconut source)


def escapeRefSheetName(name: str) -> str:  #220 (line in Coconut source)
    """
    escapeRefSheetName :: Text -> Text
    """  #223 (line in Coconut source)
    return "'" + name.replace("'", "''") + "'"  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeRefSheetName)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def unEscapeRefSheetName(name: str) -> str:  #227 (line in Coconut source)
    """
    unEscapeRefSheetName :: Text -> Text
    """  #230 (line in Coconut source)
    _coconut_where_is_quoted_0 = len(name) >= 2 and name[0] == name[-1] == "'"  #232 (line in Coconut source)
    _coconut_where_inner_0 = name[1:-1] if _coconut_where_is_quoted_0 else name  #233 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_inner_0.replace)("''", "'")  #231 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unEscapeRefSheetName)  #227 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def _in_sheet(read: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_1]], ref: str) -> Maybe[(_coconut.typing.Tuple[str, _coconut_typevar_A_1])]:  #236 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_bang_0, _coconut_where_place_0 = ref.partition("!")  #241 (line in Coconut source)


    if _coconut_where_bang_0 and "!" not in _coconut_where_place_0:  #238 (line in Coconut source)
        return _coconut_tail_call_of(read(_coconut_where_place_0).__fmap__)(_coconut_partial((_coconut_comma_op), unEscapeRefSheetName(_coconut_where_name_0)))  #237 (line in Coconut source)
    return nothing  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_sheet)  #236 (line in Coconut source)


def mkForeignSingleCellRef(sheet: str, coord: CellCoord) -> CellRef:  #244 (line in Coconut source)
    """
    mkForeignSingleCellRef :: Text -> CellCoord -> CellRef
    -- a place in another sheet
    """  #248 (line in Coconut source)
    return f"{escapeRefSheetName(sheet)}!{singleCellRef_(coord)}"  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkForeignSingleCellRef)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def fromForeignSingleCellRef(ref: CellRef) -> Maybe[(_coconut.typing.Tuple[str, CellCoord])]:  #252 (line in Coconut source)
    """
    fromForeignSingleCellRef :: CellRef -> Maybe (Text, CellCoord)
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_in_sheet)(_coord, ref)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromForeignSingleCellRef)  #252 (line in Coconut source)


def mkRange(start: (_coconut.typing.Tuple[RowIndex, ColumnIndex]), end: (_coconut.typing.Tuple[RowIndex, ColumnIndex])) -> Range:  #259 (line in Coconut source)
    """
    mkRange :: (RowIndex, ColumnIndex) -> (RowIndex, ColumnIndex) -> Range
    -- from its first place to its last one
    """  #263 (line in Coconut source)
    return f"{singleCellRef(start)}:{singleCellRef(end)}"  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRange)  #259 (line in Coconut source)


def mkRange_(start: CellCoord, end: CellCoord) -> Range:  #267 (line in Coconut source)
    """
    mkRange' :: (RowCoord, ColumnCoord) -> (RowCoord, ColumnCoord) -> Range
    """  #270 (line in Coconut source)
    return f"{singleCellRef_(start)}:{singleCellRef_(end)}"  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRange_)  #267 (line in Coconut source)


def mkForeignRange(sheet: str, start: CellCoord, end: CellCoord) -> Range:  #274 (line in Coconut source)
    """
    mkForeignRange :: Text -> CellCoord -> CellCoord -> Range
    """  #277 (line in Coconut source)
    return f"{escapeRefSheetName(sheet)}!{mkRange_(start, end)}"  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkForeignRange)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _range(ref: str) -> Maybe[RangeCoord]:  #281 (line in Coconut source)
    _coconut_where_start_0, _coconut_where_colon_0, _coconut_where_end_0 = ref.partition(":")  #286 (line in Coconut source)


    if _coconut_where_colon_0:  #282 (line in Coconut source)
        return _coconut_tail_call_of(_coord(_coconut_where_start_0).__bind__)(lambda a: _coord(_coconut_where_end_0).__fmap__(lambda b: (a, b)))  #282 (line in Coconut source)
    return nothing  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #281 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def fromRange_(ref: Range) -> Maybe[RangeCoord]:  #289 (line in Coconut source)
    """
    fromRange' :: Range -> Maybe RangeCoord
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_without_sheet(ref).__bind__)(_range)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRange_)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def fromRange(ref: Range) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[RowIndex, ColumnIndex]), (_coconut.typing.Tuple[RowIndex, ColumnIndex])])]:  #296 (line in Coconut source)
    """
    fromRange :: Range -> Maybe ((RowIndex, ColumnIndex), (RowIndex, ColumnIndex))
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(fromRange_(ref).__fmap__)(_coconut_partial(mapBoth, _place))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRange)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def fromForeignRange(ref: Range) -> Maybe[(_coconut.typing.Tuple[str, RangeCoord])]:  #303 (line in Coconut source)
    """
    fromForeignRange :: Range -> Maybe (Text, RangeCoord)
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_in_sheet)(_range, ref)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromForeignRange)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def mkSheetName(name: str) -> Maybe[str]:  #310 (line in Coconut source)
    """
    mkSheetName :: Text -> Maybe SheetName
    -- the name, if a sheet can have it
    """  #314 (line in Coconut source)
    if 1 <= len(name) <= 31 and not set(name) & set("\0\3:\\*?/[]") and name[0] != "'" != name[-1]:  #317 (line in Coconut source)
        return _coconut_tail_call_of(Just)(name)  #316 (line in Coconut source)
    return nothing  #320 (line in Coconut source)


# Dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSheetName)  #310 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    def _base_date(base: DateBase) -> Day:  #327 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #327 (line in Coconut source)
            if _coconut.isinstance(base, DateBase1900) or _coconut.isinstance(base, DateBase1904):  #327 (line in Coconut source)
                pass  #327 (line in Coconut source)
            else:  #327 (line in Coconut source)
                _coconut.match_must_be_total(base)  #327 (line in Coconut source)
        if _coconut.isinstance(base, DateBase1900):  #329 (line in Coconut source)
            return fromGregorian(1899, 12, 30)  #329 (line in Coconut source)
        if _coconut.isinstance(base, DateBase1904):  #330 (line in Coconut source)
            return fromGregorian(1904, 1, 1)  #330 (line in Coconut source)


        raise _coconut.NotImplementedError  #327 (line in Coconut source)
else:  #327 (line in Coconut source)
    @_coconut_tco  #327 (line in Coconut source)
    @_coconut_match_params('1 base', {"base": 'DateBase', "return": 'Day'})  #327 (line in Coconut source)
    def _base_date(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        if not _coconut_match_check_2:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, DateBase1900):  #329 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is DateBase1900 and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, DateBase1900, 'DateBase1900', 0)  #329 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_2 = True  #329 (line in Coconut source)
            if _coconut_match_check_2:  #329 (line in Coconut source)

                return _coconut_tail_call_of(fromGregorian)(1899, 12, 30)  #329 (line in Coconut source)

        if not _coconut_match_check_2:  #330 (line in Coconut source)
            if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, DateBase1904):  #330 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is DateBase1904 and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, DateBase1904, 'DateBase1904', 0)  #330 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_2 = True  #330 (line in Coconut source)
            if _coconut_match_check_2:  #330 (line in Coconut source)

                return _coconut_tail_call_of(fromGregorian)(1904, 1, 1)  #330 (line in Coconut source)



        if _coconut_match_check_2 is False:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _base_date', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)




_DAY = 24 * 60 * 60  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def dateFromNumber(base: DateBase, x: float) -> UTCTime:  #336 (line in Coconut source)
    """
    dateFromNumber :: RealFrac t => DateBase -> t -> UTCTime
    -- (1900 has a 29th of February in spreadsheets, which is day 60; it's
    -- the 1st of March here)
    """  #341 (line in Coconut source)
    _coconut_where_early_0 = base == DateBase1900()  #346 (line in Coconut source)
    _coconut_where_fixed_0 = x + 1 if _coconut_where_early_0 and x < 60 else 61 if _coconut_where_early_0 and x < 61 else x  #347 (line in Coconut source)
    _coconut_where_days_0 = int(_coconut_where_fixed_0 // 1)  #348 (line in Coconut source)


    return _coconut_tail_call_of(UTCTime)(  #342 (line in Coconut source)
        addDays(_coconut_where_days_0, _base_date(base)),  #343 (line in Coconut source)
        picosecondsToDiffTime(round((_coconut_where_fixed_0 - _coconut_where_days_0) * _DAY * 10**12)))  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dateFromNumber)  #336 (line in Coconut source)


def dateToNumber(base: DateBase, time: UTCTime) -> float:  #351 (line in Coconut source)
    """
    dateToNumber :: Fractional a => DateBase -> UTCTime -> a
    """  #354 (line in Coconut source)
    _coconut_where_days_1 = diffDays(time.utctDay, _base_date(base))  #356 (line in Coconut source)
    _coconut_where_is_early_0 = base == DateBase1900() and time.utctDay < fromGregorian(1900, 3, 1)  #357 (line in Coconut source)


    return _coconut_where_days_1 - _coconut_where_is_early_0 + float(time.utctDayTime) / _DAY  #355 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dateToNumber)  #351 (line in Coconut source)


__all__ = [  #360 (line in Coconut source)
    "RowIndex",  #361 (line in Coconut source)
    "ColumnIndex",  #362 (line in Coconut source)
    "CellRef",  #363 (line in Coconut source)
    "Range",  #364 (line in Coconut source)
    "SqRef",  #365 (line in Coconut source)
    "Formula",  #366 (line in Coconut source)
    "RowCoord",  #367 (line in Coconut source)
    "RowAbs",  #368 (line in Coconut source)
    "RowRel",  #369 (line in Coconut source)
    "ColumnCoord",  #370 (line in Coconut source)
    "ColumnAbs",  #371 (line in Coconut source)
    "ColumnRel",  #372 (line in Coconut source)
    "CellCoord",  #373 (line in Coconut source)
    "RangeCoord",  #374 (line in Coconut source)
    "ErrorType",  #375 (line in Coconut source)
    "CellValue",  #376 (line in Coconut source)
    "CellText",  #377 (line in Coconut source)
    "CellDouble",  #378 (line in Coconut source)
    "CellBool",  #379 (line in Coconut source)
    "CellRich",  #380 (line in Coconut source)
    "CellError",  #381 (line in Coconut source)
    "DateBase",  #382 (line in Coconut source)
    "DateBase1900",  #383 (line in Coconut source)
    "DateBase1904",  #384 (line in Coconut source)
    "columnIndexToText",  #385 (line in Coconut source)
    "textToColumnIndex",  #386 (line in Coconut source)
    "int2col",  #387 (line in Coconut source)
    "col2int",  #388 (line in Coconut source)
    "rowIndexToText",  #389 (line in Coconut source)
    "coord2col",  #390 (line in Coconut source)
    "coord2row",  #391 (line in Coconut source)
    "col2coord",  #392 (line in Coconut source)
    "row2coord",  #393 (line in Coconut source)
    "mapBoth",  #394 (line in Coconut source)
    "singleCellRef",  #395 (line in Coconut source)
    "singleCellRef_",  #396 (line in Coconut source)
    "fromSingleCellRef_",  #397 (line in Coconut source)
    "fromSingleCellRef",  #398 (line in Coconut source)
    "fromSingleCellRefNoting",  #399 (line in Coconut source)
    "escapeRefSheetName",  #400 (line in Coconut source)
    "unEscapeRefSheetName",  #401 (line in Coconut source)
    "mkForeignSingleCellRef",  #402 (line in Coconut source)
    "fromForeignSingleCellRef",  #403 (line in Coconut source)
    "mkRange",  #404 (line in Coconut source)
    "mkRange_",  #405 (line in Coconut source)
    "mkForeignRange",  #406 (line in Coconut source)
    "fromRange_",  #407 (line in Coconut source)
    "fromRange",  #408 (line in Coconut source)
    "fromForeignRange",  #409 (line in Coconut source)
    "mkSheetName",  #410 (line in Coconut source)
    "dateFromNumber",  #411 (line in Coconut source)
    "dateToNumber"]  #412 (line in Coconut source)
