#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf112ba09

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/DataFrame/Internal/Column.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
DataFrame.Internal.Column: a column, which is its elements and the type that they have.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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


if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from prelude.base.show import show  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import Nothing  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.These import That  #7 (line in Coconut source)
from prelude.Data.These import These  #7 (line in Coconut source)
from prelude.Data.These import These_  #7 (line in Coconut source)
from prelude.Data.These import This  #7 (line in Coconut source)
from prelude.DataFrame.Errors import TypeMismatchException  #8 (line in Coconut source)
from prelude.DataFrame.Internal.Types import Type  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Types import baseType  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Types import commonType  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Types import conform  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Types import isNullable  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Types import nullable  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Types import sameType  #9 (line in Coconut source)
from prelude.DataFrame.Internal.Types import typeName  #9 (line in Coconut source)


class Column(_coconut.NamedTuple("Column", [("tp", 'Type'), ("values", 'T.Tuple[T.Any, ...]')])):  #21 (line in Coconut source)
    """
    data Column
    -- a column of Maybes with nothing missing equals one of what's in them
    """  #25 (line in Coconut source)

    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('tp', 'values')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        tp: Type  #21 (line in Coconut source)
        values: T.Tuple[T.Any, ...]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, values,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #27 (line in Coconut source)
        return (_coconut.isinstance)(other, Column) and tuple(narrowed(self)) == tuple(narrowed(other))  #28 (line in Coconut source)


    def __hash__(self) -> int:  #30 (line in Coconut source)
        return hash(tuple(narrowed(self)))  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __show__(self) -> str:  #32 (line in Coconut source)
        return _coconut_tail_call_of(show)((list)(self.values))  #32 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'values'))  #32 (line in Coconut source)

def fromList(xs: _coconut.typing.Iterable[T.Any], tp: Type=None) -> Column:  #35 (line in Coconut source)
    """
    fromList :: Columnable a => [a] -> Column
    -- a column of these elements, whose type can be given too:
    --  fromList([1, None]) is a column of Maybe[int]
    """  #40 (line in Coconut source)
    values = tuple(xs)  #41 (line in Coconut source)
    found = commonType(values) if tp is None else tp  #42 (line in Coconut source)
    return Column(found, tuple((conform(found, x) for x in values)))  #43 (line in Coconut source)


#: fromVector :: Columnable a => Vector a -> Column
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #35 (line in Coconut source)


fromVector = fromList  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def toColumn(xs: _coconut.typing.Union[Column, _coconut.typing.Iterable[T.Any]]) -> Column:  #50 (line in Coconut source)
    """The column that a list is, for functions that take either."""  #51 (line in Coconut source)
    if (_coconut.isinstance)(xs, Column):  #52 (line in Coconut source)
        return xs  #52 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(xs)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toColumn)  #50 (line in Coconut source)


def toList(column: Column) -> T.List[T.Any]:  #55 (line in Coconut source)
    """
    toList :: Columnable a => Column -> [a]
    """  #58 (line in Coconut source)
    return list(column.values)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #55 (line in Coconut source)


def columnLength(column: Column) -> int:  #62 (line in Coconut source)
    """
    columnLength :: Column -> Int
    """  #65 (line in Coconut source)
    return len(column.values)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnLength)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def columnTypeString(column: Column) -> str:  #69 (line in Coconut source)
    """
    columnTypeString :: Column -> String
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(typeName)(column.tp)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnTypeString)  #69 (line in Coconut source)


def hasMissing(column: Column) -> bool:  #76 (line in Coconut source)
    """
    hasMissing :: Column -> Bool
    """  #79 (line in Coconut source)
    return isNullable(column.tp) and nothing in column.values  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasMissing)  #76 (line in Coconut source)


def numElements(column: Column) -> int:  #83 (line in Coconut source)
    """
    numElements :: Column -> Int
    -- how many aren't missing
    """  #87 (line in Coconut source)
    return len(presentValues(column))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numElements)  #83 (line in Coconut source)


def presentValues(column: Column) -> T.List[T.Any]:  #91 (line in Coconut source)
    """The elements that aren't missing, without their Justs."""  #92 (line in Coconut source)
    return (  #93 (line in Coconut source)
        [x.x for x in column.values if (isinstance)(x, Just)] if isNullable(column.tp)  #94 (line in Coconut source)
        else list(column.values))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(presentValues)  #91 (line in Coconut source)


def isNumeric(column: Column) -> bool:  #99 (line in Coconut source)
    """
    isNumeric :: Column -> Bool
    """  #102 (line in Coconut source)
    return baseType(column.tp) in (int, float)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNumeric)  #99 (line in Coconut source)


def ensureNullable(column: Column) -> Column:  #106 (line in Coconut source)
    """
    ensureNullable :: Column -> Column
    """  #109 (line in Coconut source)
    return column if isNullable(column.tp) else Column(  #110 (line in Coconut source)
        nullable(column.tp), tuple(map(Just, column.values)))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensureNullable)  #106 (line in Coconut source)


def narrowed(column: Column) -> Column:  #115 (line in Coconut source)
    """The column without its Justs, if nothing is missing."""  #116 (line in Coconut source)
    return (  #117 (line in Coconut source)
        Column(baseType(column.tp), tuple((x.x for x in column.values)))  #118 (line in Coconut source)
        if isNullable(column.tp) and nothing not in column.values else column)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(narrowed)  #115 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def expandColumn(n: int, column: Column) -> Column:  #123 (line in Coconut source)
    """
    expandColumn :: Int -> Column -> Column
    -- at least n elements, with missing ones at the end
    """  #127 (line in Coconut source)
    if columnLength(column) >= n:  #128 (line in Coconut source)
        return column  #128 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(column, (), n)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expandColumn)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def leftExpandColumn(n: int, column: Column) -> Column:  #131 (line in Coconut source)
    """
    leftExpandColumn :: Int -> Column -> Column
    """  #134 (line in Coconut source)
    if columnLength(column) >= n:  #135 (line in Coconut source)
        return column  #135 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(  #135 (line in Coconut source)
        column, (nothing,) * (n - columnLength(column)), n)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leftExpandColumn)  #131 (line in Coconut source)


def _padded(column: Column, before: T.Tuple[T.Any, ...], n: int) -> Column:  #140 (line in Coconut source)
    full = ensureNullable(column)  #141 (line in Coconut source)
    values = before + full.values  #142 (line in Coconut source)
    return Column(full.tp, values + (nothing,) * (n - len(values)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #140 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def gather(indices: _coconut.typing.Sequence[int], column: Column) -> Column:  #146 (line in Coconut source)
    """
    atIndicesStable :: VU.Vector Int -> Column -> Column
    -- the elements at these places
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(column._replace)(values=tuple(map(column.values.__getitem__, indices)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gather)  #146 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def gatherMaybe(indices: _coconut.typing.Sequence[_coconut.typing.Optional[int]], column: Column) -> Column:  #154 (line in Coconut source)
    """
    gatherWithSentinel :: VU.Vector Int -> Column -> Column
    -- the same, where None is for one that's missing
    """  #158 (line in Coconut source)
    if None not in indices:  #159 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #160 (line in Coconut source)
        return _coconut_tail_call_of(gather)(T.cast(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0], indices), column)  #160 (line in Coconut source)
    full = ensureNullable(column)  #161 (line in Coconut source)
    return Column(  #162 (line in Coconut source)
        full.tp, tuple((nothing if i is None else full.values[i] for i in indices)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gatherMaybe)  #154 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def appendColumns(columns: _coconut.typing.Sequence[Column]) -> Column:  #167 (line in Coconut source)
    """
    mappendColumnsEither :: Column -> Column -> Column
    -- one after the other, which are of Any if their types differ
    """  #171 (line in Coconut source)
    if all((c.tp == columns[0].tp for c in columns)):  #174 (line in Coconut source)
        return Column(columns[0].tp, tuple(flatten((c.values for c in columns))))  #173 (line in Coconut source)
    return _coconut_tail_call_of(_append_different)(columns)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendColumns)  #167 (line in Coconut source)


def _append_different(columns: _coconut.typing.Sequence[Column]) -> Column:  #179 (line in Coconut source)
    missing = any((isNullable(c.tp) for c in columns))  #180 (line in Coconut source)
    bases = list(dict.fromkeys((baseType(c.tp) for c in columns)))  #181 (line in Coconut source)
    base = (  #182 (line in Coconut source)
        bases[0] if len(bases) == 1  #183 (line in Coconut source)
        else float if set(bases) == {int, float}  #184 (line in Coconut source)
        else T.Any)  #185 (line in Coconut source)
    tp = nullable(base) if missing else base  #187 (line in Coconut source)
    return Column(tp, tuple((conform(tp, x) for c in columns for x in c.values)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append_different)  #179 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def zipTheseColumns(a: Column, b: Column) -> Column:  #191 (line in Coconut source)
    """
    zipTheseColumns :: Column -> Column -> Column
    -- Theses of what's in the same row of both, and of what's only in one
    """  #195 (line in Coconut source)
    n = max(columnLength(a), columnLength(b))  #196 (line in Coconut source)
    xs, ys = (expandColumn(n, ensureNullable(c)).values for c in (a, b))  #197 (line in Coconut source)
    tp = T.cast(T.Any, These_)[baseType(a.tp), baseType(b.tp)]  #198 (line in Coconut source)
    return _coconut_tail_call_of(narrowed)(Column(nullable(tp), tuple(map(_these, xs, ys))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipTheseColumns)  #191 (line in Coconut source)


if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _these(a: Maybe[T.Any], b: Maybe[T.Any]) -> Maybe[T.Any]:  #202 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #202 (line in Coconut source)
            if _coconut.isinstance(a, _coconut.unhandled_data_type(Just, 1)[0] or Just) and _coconut.isinstance(a, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #202 (line in Coconut source)
                pass  #202 (line in Coconut source)
            elif _coconut.isinstance(a, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #202 (line in Coconut source)
                _coconut.match_unhandled(a)  #202 (line in Coconut source)
                if _coconut.isinstance(b, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(b, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #202 (line in Coconut source)
                    pass  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut.match_must_be_total(b)  #202 (line in Coconut source)
            elif _coconut.isinstance(a, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #202 (line in Coconut source)
                _coconut.match_unhandled(a)  #202 (line in Coconut source)
                if _coconut.isinstance(b, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(b, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #202 (line in Coconut source)
                    pass  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut.match_must_be_total(b)  #202 (line in Coconut source)
            else:  #202 (line in Coconut source)
                _coconut.match_must_be_total(a)  #202 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        _coconut_case_item_0 = a  #204 (line in Coconut source)
        _coconut_case_item_1 = b  #204 (line in Coconut source)
        if _coconut.bool():  #204 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #204 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #204 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #204 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #204 (line in Coconut source)
            return Just(These(_coconut_case_a_0, _coconut_case_b_0))  #204 (line in Coconut source)
        _coconut_case_item_2 = a  #205 (line in Coconut source)
        _coconut_case_item_3 = b  #205 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #205 (line in Coconut source)
        if _coconut.bool():  #205 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #205 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_0)  #205 (line in Coconut source)
            _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_2))[0]  #205 (line in Coconut source)
            return Just(This(_coconut_case_a_1))  #205 (line in Coconut source)
        _coconut_case_item_4 = a  #206 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #206 (line in Coconut source)
        _coconut_case_item_5 = b  #206 (line in Coconut source)
        if _coconut.bool():  #206 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_1)  #206 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Just)  #206 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_5))[0]  #206 (line in Coconut source)
            return Just(That(_coconut_case_b_1))  #206 (line in Coconut source)
        _coconut_case_item_6 = a  #207 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #207 (line in Coconut source)
        _coconut_case_item_7 = b  #207 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #207 (line in Coconut source)
        if _coconut.bool():  #207 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_2)  #207 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_3)  #207 (line in Coconut source)
            return nothing  #207 (line in Coconut source)


        raise _coconut.NotImplementedError  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('2 a, b', {"a": 'Maybe[T.Any]', "b": 'Maybe[T.Any]', "return": 'Maybe[T.Any]'})  #202 (line in Coconut source)
    def _these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        if not TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #202 (line in Coconut source)
        if not _coconut_match_check_0:  #204 (line in Coconut source)
            if not TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #204 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #204 (line in Coconut source)
                if _coconut_match_args_len == 2:  #204 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #204 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #204 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #204 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_1 is not None):  #204 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #204 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_1[0]  #204 (line in Coconut source)
                            if not _coconut_match_kwargs:  #204 (line in Coconut source)
                                _coconut_match_check_0 = True  #204 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #204 (line in Coconut source)
                            _coconut_match_check_0 = None  #204 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #204 (line in Coconut source)
                if _coconut_match_check_0:  #204 (line in Coconut source)
                    a = _coconut_match_set_name_a  #204 (line in Coconut source)
                    b = _coconut_match_set_name_b  #204 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(These(a, b))  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #205 (line in Coconut source)
                if _coconut_match_args_len == 2:  #205 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #205 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #205 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #205 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #205 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                        if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_3 is not None):  #205 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_8[0]  #205 (line in Coconut source)
                            if not _coconut_match_kwargs:  #205 (line in Coconut source)
                                _coconut_match_check_0 = True  #205 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #205 (line in Coconut source)
                            _coconut_match_check_0 = None  #205 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #205 (line in Coconut source)
                if _coconut_match_check_0:  #205 (line in Coconut source)
                    a = _coconut_match_set_name_a  #205 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(This(a))  #205 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            if not TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) if _coconut_match_args_len == 2 else False  #206 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #206 (line in Coconut source)
                if _coconut_match_args_len == 2:  #206 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #206 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #206 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and ((not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_10 or _coconut.isinstance(_coconut_match_temp_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #206 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_10 else _coconut_match_temp_10  # type: _coconut_matched_fields  #206 (line in Coconut source)
                        if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_11 is not None):  #206 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_11[0]  #206 (line in Coconut source)
                            if not _coconut_match_kwargs:  #206 (line in Coconut source)
                                _coconut_match_check_0 = True  #206 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #206 (line in Coconut source)
                            _coconut_match_check_0 = None  #206 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #206 (line in Coconut source)
                if _coconut_match_check_0:  #206 (line in Coconut source)
                    b = _coconut_match_set_name_b  #206 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(That(b))  #206 (line in Coconut source)

        if not _coconut_match_check_0:  #207 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #207 (line in Coconut source)
                if _coconut_match_args_len == 2:  #207 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #207 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #207 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and ((not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))):  #207 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #207 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #207 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #207 (line in Coconut source)
                            if not _coconut_match_kwargs:  #207 (line in Coconut source)
                                _coconut_match_check_0 = True  #207 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #207 (line in Coconut source)
                            _coconut_match_check_0 = None  #207 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #207 (line in Coconut source)
                if _coconut_match_check_0:  #207 (line in Coconut source)

                    return nothing  #207 (line in Coconut source)



        if not _coconut_match_check_0:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _these', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #202 (line in Coconut source)




@_coconut_tco  #210 (line in Coconut source)
def asColumnOf(  #210 (line in Coconut source)
    tp: Type,  #211 (line in Coconut source)
    column: Column,  #212 (line in Coconut source)
    name: Maybe[str]=nothing,  #213 (line in Coconut source)
    function: Maybe[str]=nothing  #214 (line in Coconut source)
    ) -> Column:  #215 (line in Coconut source)
    """
    The column as one of another type, which has to be the one that it has, give
    or take Maybe: one that could have missing values, but doesn't, can be used
    as one that couldn't.
    """  #220 (line in Coconut source)
    if tp is T.Any or column.tp == tp:  #221 (line in Coconut source)
        return column  #222 (line in Coconut source)
    if sameType(tp, column.tp):  #223 (line in Coconut source)
        return column  #224 (line in Coconut source)
    if isNullable(tp) and sameType(baseType(tp), column.tp):  #225 (line in Coconut source)
        return _coconut_tail_call_of(ensureNullable)(column)  #226 (line in Coconut source)
    if sameType(tp, baseType(column.tp)) and not hasMissing(column):  #227 (line in Coconut source)
        return _coconut_tail_call_of(narrowed)(column)  #228 (line in Coconut source)
    raise TypeMismatchException(typeName(tp), typeName(column.tp), name, function)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asColumnOf)  #210 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    def hashable(x: T.Any) -> T.Any:  #232 (line in Coconut source)
        """An element as something that can be in a set, which a list can't."""  #232 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        if _coconut.isinstance(x, list):  #235 (line in Coconut source)
            _coconut_case_x_0 = x  #235 (line in Coconut source)
            return ("list", tuple(map(hashable, _coconut_case_x_0)))  #235 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #236 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #236 (line in Coconut source)
            return ("Just", hashable(_coconut_case_x_1))  #236 (line in Coconut source)
        if _coconut.isinstance(x, dict):  #237 (line in Coconut source)
            _coconut_case_x_2 = x  #237 (line in Coconut source)
            return ("Map", frozenset(((k, hashable(v)) for k, v in _coconut_case_x_2.items())))  #238 (line in Coconut source)
        return x  #239 (line in Coconut source)


else:  #232 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #232 (line in Coconut source)
    def hashable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        """An element as something that can be in a set, which a list can't."""  #232 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_16, list):  #235 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                x = _coconut_match_set_name_x  #235 (line in Coconut source)

                return ("list", tuple(map(hashable, x)))  #235 (line in Coconut source)

        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #236 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_1 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #236 (line in Coconut source)
                        _coconut_match_check_1 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, Just, 'Just', 1, ())  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                x = _coconut_match_set_name_x  #236 (line in Coconut source)

                return ("Just", hashable(x))  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #237 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_19, dict):  #237 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                x = _coconut_match_set_name_x  #237 (line in Coconut source)

                return ("Map", frozenset(((k, hashable(v)) for k, v in x.items())))  #238 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #239 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_20  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_1 = True  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                x = _coconut_match_set_name_x  #239 (line in Coconut source)

                return x  #239 (line in Coconut source)



        if not _coconut_match_check_1:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hashable', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #232 (line in Coconut source)




__all__ = [  #242 (line in Coconut source)
    "appendColumns",  #243 (line in Coconut source)
    "asColumnOf",  #244 (line in Coconut source)
    "Column",  #245 (line in Coconut source)
    "columnLength",  #246 (line in Coconut source)
    "columnTypeString",  #247 (line in Coconut source)
    "ensureNullable",  #248 (line in Coconut source)
    "expandColumn",  #249 (line in Coconut source)
    "fromList",  #250 (line in Coconut source)
    "fromVector",  #251 (line in Coconut source)
    "gather",  #252 (line in Coconut source)
    "gatherMaybe",  #253 (line in Coconut source)
    "hashable",  #254 (line in Coconut source)
    "hasMissing",  #255 (line in Coconut source)
    "isNumeric",  #256 (line in Coconut source)
    "leftExpandColumn",  #257 (line in Coconut source)
    "narrowed",  #258 (line in Coconut source)
    "numElements",  #259 (line in Coconut source)
    "presentValues",  #260 (line in Coconut source)
    "toColumn",  #261 (line in Coconut source)
    "toList",  #262 (line in Coconut source)
    "zipTheseColumns"]  #263 (line in Coconut source)
