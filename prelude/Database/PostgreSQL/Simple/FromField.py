#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1855db7d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/FromField.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.FromField: values of a type from the columns of a
row. Types are given as they are to Data.Aeson's decode: int, Maybe[str],
UTCTime, a newtype, or an alias of one.

Which of the database's types can be which type here is strict: a number has
to be of a type whose every value fits, so an int8 isn't a float, for
example, and int is an int2, int4, or int8 but not a numeric, which is a
Scientific, Decimal, or Fraction (or cast it, in the query).

A type of your own is converted by its static __fromPGField__(field, value),
which gives Ok(x), or an Errors from returnError:

    data Color(name: str):
        @staticmethod
        def __fromPGField__(f: Field, value: Maybe[bytes]) -> Conversion[Color] =
            fromField(str)(f, value) `bind` (name => (
                Ok(Color(name)) if name in COLORS else returnError(ConversionFailed, f, "not a color", Color)
            ))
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
from collections import abc as _abc  #23 (line in Coconut source)
from decimal import Decimal as _Decimal  #24 (line in Coconut source)
from fractions import Fraction as _Fraction  #25 (line in Coconut source)

from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.base.newtype import Wrapper  #29 (line in Coconut source)
from prelude.base.ok import Errors  #30 (line in Coconut source)
from prelude.base.ok import Ok  #30 (line in Coconut source)
from prelude.base.rows import _is_enumeration  #31 (line in Coconut source)
from prelude.base.rows import _is_subclass  #31 (line in Coconut source)
from prelude.base.rows import _name_of  #31 (line in Coconut source)
from prelude.base.rows import _variants  #31 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Left  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.base.types import Right  #32 (line in Coconut source)
from prelude.base.types import either  #32 (line in Coconut source)
from prelude.base.types import maybe  #32 (line in Coconut source)
from prelude.base.types import nothing  #32 (line in Coconut source)
from prelude.Data.Aeson import Value  #43 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #43 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #44 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #44 (line in Coconut source)
from prelude.Data.Int import Int16  #45 (line in Coconut source)
from prelude.Data.Int import Int32  #45 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #46 (line in Coconut source)
from prelude.Data.Scientific import scientific  #46 (line in Coconut source)
from prelude.Data.Time import Day  #47 (line in Coconut source)
from prelude.Data.Time import LocalTime  #47 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #47 (line in Coconut source)
from prelude.Data.Time import UTCTime  #47 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #47 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #48 (line in Coconut source)
from prelude.Data.UUID import UUID  #49 (line in Coconut source)
from prelude.Data.UUID import fromString  #49 (line in Coconut source)
from prelude.base.io import unIO  #50 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import fformat  #51 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import fname  #51 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import ftable  #51 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import ftablecol  #51 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import unescapeBytea  #51 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Binary as _BinaryFormat  #58 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Format  #58 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Oid  #58 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Arrays import Array as _Array  #59 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Arrays import ArrayFormat  #59 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Arrays import Plain as _Plain  #59 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Arrays import arrayFormat  #59 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Arrays import fmt  #59 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Conversion  #62 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Field  #62 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import SomePostgreSqlException  #62 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import Finite  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import Unbounded  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseCalendarDiffTime  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseDate  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseDay  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseLocalTime  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseLocalTimestamp  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseTimeOfDay  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseUTCTime  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseUTCTimestamp  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseZonedTime  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseZonedTimestamp  #65 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo import Array  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo import TypeInfo  #79 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo import getTypeInfo  #79 (line in Coconut source)
import prelude.Database.PostgreSQL.Simple.TypeInfo.Static as TI  #80 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Binary  #81 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Null  #81 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import PGArray  #81 (line in Coconut source)
from prelude.util import field_types  #82 (line in Coconut source)
from prelude.util import type_parts  #82 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #85 (line in Coconut source)
if TYPE_CHECKING:  #85 (line in Coconut source)
    FieldParser = _coconut.TypeAliasType("FieldParser", '_coconut.typing.Callable[[Field, Maybe[bytes]], Conversion[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    FieldParser = _coconut_type_alias('FieldParser', '_coconut.typing.Callable[[Field, Maybe[bytes]], Conversion[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #85 (line in Coconut source)



# Exceptions:


class ResultError(SomePostgreSqlException):  #91 (line in Coconut source)
    """
    data ResultError = Incompatible {..} | UnexpectedNull {..} | ConversionFailed {..}
    -- why a value isn't of the type that it should be; errSQLTableOid and
    --  errSQLField are the table and the name of its column
    """  #96 (line in Coconut source)

    def __init__(  #98 (line in Coconut source)
        self,  #99 (line in Coconut source)
        errSQLType: str="",  #100 (line in Coconut source)
        errSQLTableOid: Maybe[Oid]=nothing,  #101 (line in Coconut source)
        errSQLField: str="",  #102 (line in Coconut source)
        errHaskellType: str="",  #103 (line in Coconut source)
        errMessage: str=""  #104 (line in Coconut source)
        ) -> None:  #105 (line in Coconut source)
        super().__init__(  #106 (line in Coconut source)
            errSQLType, errSQLTableOid, errSQLField, errHaskellType, errMessage)  #107 (line in Coconut source)
        self.errSQLType = errSQLType  # NOQA (an exception's fields)  #109 (line in Coconut source)
        self.errSQLTableOid = errSQLTableOid  # NOQA (an exception's fields)  #110 (line in Coconut source)
        self.errSQLField = errSQLField  # NOQA (an exception's fields)  #111 (line in Coconut source)
        self.errHaskellType = errHaskellType  # NOQA (an exception's fields)  #112 (line in Coconut source)
        self.errMessage = errMessage  # NOQA (an exception's fields)  #113 (line in Coconut source)


    def __str__(self) -> str:  #115 (line in Coconut source)
        return (f"{self.errSQLType} as {self.errHaskellType}: {self.errMessage}"  #116 (line in Coconut source)
            + (f" (in column {self.errSQLField!r})" if self.errSQLField else ""))  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #115 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

class Incompatible(ResultError):  #121 (line in Coconut source)
    """The types of the column and the value aren't compatible."""  #122 (line in Coconut source)


class UnexpectedNull(ResultError):  #125 (line in Coconut source)
    """NULL, for a type that has no such value."""  #126 (line in Coconut source)


class ConversionFailed(ResultError):  #129 (line in Coconut source)
    """The value isn't one that can be converted."""  #130 (line in Coconut source)


# Fields:


def typeOid(field: Field) -> Oid:  #136 (line in Coconut source)
    """
    typeOid :: Field -> Oid
    """  #139 (line in Coconut source)
    return field.typeOid  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeOid)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def typeInfo(field: Field) -> TypeInfo:  #143 (line in Coconut source)
    """
    typeInfo :: Field -> Conversion TypeInfo
    -- (which can ask the database, the first time that a connection has a
    --  type that isn't in every database)
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(typeInfoByOid)(field, field.typeOid)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeInfo)  #143 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def typeInfoByOid(field: Field, oid: Oid) -> TypeInfo:  #152 (line in Coconut source)
    """
    typeInfoByOid :: Oid -> Conversion TypeInfo
    -- of any type in a field's database
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(getTypeInfo(field.connection, oid))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeInfoByOid)  #152 (line in Coconut source)


def typename(field: Field) -> str:  #160 (line in Coconut source)
    """
    typename :: Field -> Conversion ByteString
    -- such as "int4"
    """  #164 (line in Coconut source)
    return typeInfo(field).typname  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typename)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def name(field: Field) -> Maybe[str]:  #168 (line in Coconut source)
    """
    name :: Field -> Maybe ByteString
    -- the column's name
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.decode()) if TYPE_CHECKING else _coconut.operator.methodcaller("decode")), fname(field.result, field.column))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def tableOid(field: Field) -> Maybe[Oid]:  #176 (line in Coconut source)
    """
    tableOid :: Field -> Maybe Oid
    -- the table that a column is from, if it's a table's
    """  #180 (line in Coconut source)
    _coconut_where_oid_0 = ftable(field.result, field.column)  #182 (line in Coconut source)


    if _coconut_where_oid_0 == Oid(0):  #181 (line in Coconut source)
        return nothing  #181 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_coconut_where_oid_0)  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableOid)  #176 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def tableColumn(field: Field) -> int:  #185 (line in Coconut source)
    """
    tableColumn :: Field -> Int
    -- which of its table's columns it is, from 1
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(ftablecol)(field.result, field.column)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableColumn)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def format_(field: Field) -> Format:  #193 (line in Coconut source)
    """
    format :: Field -> Format
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(fformat)(field.result, field.column)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(format_)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def returnError(  #200 (line in Coconut source)
    make: _coconut.typing.Callable[[str, Maybe[Oid], str, str, str], Exception],  #201 (line in Coconut source)
    field: Field,  #202 (line in Coconut source)
    msg: str,  #203 (line in Coconut source)
    tp: T.Any=T.Any  #204 (line in Coconut source)
    ) -> Conversion[T.Any]:  #205 (line in Coconut source)
    """
    returnError :: (Typeable a, Exception err) =>
                   (String -> Maybe Oid -> String -> String -> String -> err) -> Field -> String -> Conversion a
    -- e.g. returnError(ConversionFailed, field, "not a color", Color)
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(Errors)([  #211 (line in Coconut source)
            make(  #213 (line in Coconut source)
                typename(field),  #214 (line in Coconut source)
                tableOid(field),  #215 (line in Coconut source)
                maybe("", ident, name(field)),  #216 (line in Coconut source)
                _name_of(tp),  #217 (line in Coconut source)
                msg),])  #218 (line in Coconut source)


# Parsers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returnError)  #200 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def fromField(tp: T.Any) -> FieldParser[T.Any]:  #227 (line in Coconut source)
    """
    fromField :: FromField a => FieldParser a
    -- overridden by a static __fromPGField__(field, value, *args) method,
    --  where args are the type's arguments
    """  #232 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #234 (line in Coconut source)


    return _coconut_tail_call_of(_field_parser)(_coconut_where_origin_0, _coconut_where_args_0)  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromField)  #227 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    Compat = _coconut.TypeAliasType("Compat", 'T.AbstractSet[Oid]')  # type: _coconut.typing.TypeAlias  #237 (line in Coconut source)
else:  #237 (line in Coconut source)
    Compat = _coconut_type_alias('Compat', 'T.AbstractSet[Oid]', _coconut.globals())  #237 (line in Coconut source)


_NAMES: Compat = frozenset(  #239 (line in Coconut source)
    [TI.nameOid, TI.textOid, TI.charOid, TI.bpcharOid, TI.varcharOid])  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)
_INT2: Compat = frozenset([TI.int2Oid,])  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)
_INT4: Compat = _INT2 | {TI.int4Oid}  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)
_INT8: Compat = _INT4 | {TI.int8Oid}  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)
_FLOATS: Compat = _INT4 | {TI.float4Oid, TI.float8Oid}  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)
_NUMBERS: Compat = _FLOATS | {TI.int8Oid, TI.numericOid}  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #246 (line in Coconut source)
_JSON: Compat = frozenset([TI.jsonOid, TI.jsonbOid])  #247 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #250 (line in Coconut source)

def _reading(  #250 (line in Coconut source)
    tp: T.Any,  #251 (line in Coconut source)
    oids: Compat,  #252 (line in Coconut source)
    read: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_1]]  #253 (line in Coconut source)
    ) -> FieldParser[_coconut_typevar_A_1]:  #254 (line in Coconut source)
    """A parser of columns with some types, which can't be NULL."""  #255 (line in Coconut source)

    if TYPE_CHECKING:  #257 (line in Coconut source)
        @_coconut_tco  #257 (line in Coconut source)
        def parse(f: Field, value: Maybe[bytes]) -> Conversion[_coconut_typevar_A_1]:  #257 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #257 (line in Coconut source)
                if _coconut.isinstance(value, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(value, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #257 (line in Coconut source)
                    pass  #257 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    _coconut.match_must_be_total(value)  #257 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
            if f.typeOid not in oids:  #259 (line in Coconut source)
                return returnError(  #259 (line in Coconut source)
                    Incompatible, f, "types incompatible", tp)  #260 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
            if _coconut.is_instance(value, _coconut_case_instance_0):  #262 (line in Coconut source)
                return returnError(UnexpectedNull, f, "", tp)  #262 (line in Coconut source)
            if _coconut.isinstance(value, Just):  #263 (line in Coconut source)
                text = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #263 (line in Coconut source)
                return either(  #263 (line in Coconut source)
                    lambda msg: returnError(ConversionFailed, f, msg, tp), Ok, read(text))  #264 (line in Coconut source)

            raise _coconut.NotImplementedError  #257 (line in Coconut source)
    else:  #257 (line in Coconut source)
        @_coconut_tco  #257 (line in Coconut source)
        @_coconut_match_params('2 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[_coconut_typevar_A_1]'}, closure={"Field": lambda: Field, "Maybe": lambda: Maybe, "bytes": lambda: bytes, "Conversion": lambda: Conversion, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #257 (line in Coconut source)
        def parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #257 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
            if not _coconut_match_check_0:  #259 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #259 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_0 = True  #259 (line in Coconut source)
                if _coconut_match_check_0:  #259 (line in Coconut source)
                    f = _coconut_match_set_name_f  #259 (line in Coconut source)
                    if f.typeOid not in oids:  #259 (line in Coconut source)

                        return _coconut_tail_call_of(returnError)(  #259 (line in Coconut source)
                            Incompatible, f, "types incompatible", tp)  #260 (line in Coconut source)
                    else:  #259 (line in Coconut source)
                        _coconut_match_check_0 = False  #259 (line in Coconut source)

            if not _coconut_match_check_0:  #262 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #262 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #262 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #262 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #262 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #262 (line in Coconut source)
                            if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                _coconut_match_check_0 = True  #262 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #262 (line in Coconut source)
                            _coconut_match_check_0 = None  #262 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #262 (line in Coconut source)
                if _coconut_match_check_0:  #262 (line in Coconut source)
                    f = _coconut_match_set_name_f  #262 (line in Coconut source)

                    return _coconut_tail_call_of(returnError)(UnexpectedNull, f, "", tp)  #262 (line in Coconut source)

            if not _coconut_match_check_0:  #263 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #263 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #263 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #263 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #263 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_3[0]  #263 (line in Coconut source)
                            if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                _coconut_match_check_0 = True  #263 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #263 (line in Coconut source)
                            _coconut_match_check_0 = None  #263 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #263 (line in Coconut source)
                if _coconut_match_check_0:  #263 (line in Coconut source)
                    f = _coconut_match_set_name_f  #263 (line in Coconut source)
                    text = _coconut_match_set_name_text  #263 (line in Coconut source)

                    return _coconut_tail_call_of(either)(  #263 (line in Coconut source)
                        lambda msg: returnError(ConversionFailed, f, msg, tp), Ok, read(text))  #264 (line in Coconut source)


            if not _coconut_match_check_0:  #257 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def parse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #257 (line in Coconut source)




    return parse  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #250 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #270 (line in Coconut source)

def _trying(func: _coconut.typing.Callable[[str], _coconut_typevar_A_2]) -> (_coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_2]]):  #270 (line in Coconut source)
    """How to read a value, with a function that raises a ValueError if it can't."""  #271 (line in Coconut source)

    @_coconut_tco  #273 (line in Coconut source)
    def read(text: bytes) -> Either[str, _coconut_typevar_A_2]:  #273 (line in Coconut source)
        try:  #274 (line in Coconut source)
            return Right(func(text.decode("utf-8")))  #275 (line in Coconut source)
        except (ValueError, ArithmeticError) as err:  #276 (line in Coconut source)
            return _coconut_tail_call_of(Left)(str(err))  #277 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"bytes": lambda: bytes, "Either": lambda: Either, "str": lambda: str, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #273 (line in Coconut source)


    return read  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trying)  #270 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _bool(text: bytes) -> Either[str, bool]:  #282 (line in Coconut source)
    if text in (b"t", b"f"):  #283 (line in Coconut source)
        return _coconut_tail_call_of(Right)(text == b"t")  #283 (line in Coconut source)
    return _coconut_tail_call_of(Left)("")  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool)  #282 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _scientific(shown: str) -> Scientific:  #286 (line in Coconut source)
    # (NaN and the infinities aren't any)
    _coconut_where_sign_0, _coconut_where_digits_0, _coconut_where_exponent_0 = _Decimal(shown).as_tuple()  #291 (line in Coconut source)


    if (_coconut.isinstance)(_coconut_where_exponent_0, int):  #288 (line in Coconut source)
        return _coconut_tail_call_of(scientific)(int("".join(_coconut.map(str, _coconut_where_digits_0))) * (-1 if _coconut_where_sign_0 else 1), _coconut_where_exponent_0)  #288 (line in Coconut source)
    return _coconut_tail_call_of(_not_finite)(shown)  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scientific)  #286 (line in Coconut source)


def _not_finite(shown: str) -> T.Any:  #294 (line in Coconut source)
    raise ValueError(f"not a finite number: {shown}")  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_finite)  #294 (line in Coconut source)


_TEXTS: dict[T.Any, (_coconut.typing.Tuple[Compat, (_coconut.typing.Callable[[bytes], Either[str, T.Any]])])] = {  #298 (line in Coconut source)
    bool: (frozenset([TI.boolOid,]), _bool),  #299 (line in Coconut source)
    Int16: (_INT2, _trying(_coconut_base_compose(int, (Int16, 0, False)))),  #300 (line in Coconut source)
    Int32: (_INT4, _trying(_coconut_base_compose(int, (Int32, 0, False)))),  #301 (line in Coconut source)
    Oid: (frozenset([TI.oidOid,]), _trying(_coconut_base_compose(int, (Oid, 0, False)))),  #302 (line in Coconut source)
    _Fraction: (_NUMBERS, _trying(_Fraction)),  #303 (line in Coconut source)
    _Decimal: (_NUMBERS, _trying(_Decimal)),  #304 (line in Coconut source)
    Scientific: (_NUMBERS, _trying(_scientific)),  #305 (line in Coconut source)
    UTCTime: (frozenset([TI.timestamptzOid,]), parseUTCTime),  #306 (line in Coconut source)
    ZonedTime: (frozenset([TI.timestamptzOid,]), parseZonedTime),  #307 (line in Coconut source)
    LocalTime: (frozenset([TI.timestampOid,]), parseLocalTime),  #308 (line in Coconut source)
    Day: (frozenset([TI.dateOid,]), parseDay),  #309 (line in Coconut source)
    TimeOfDay: (frozenset([TI.timeOid,]), parseTimeOfDay),  #310 (line in Coconut source)
    CalendarDiffTime: (frozenset([TI.intervalOid,]), parseCalendarDiffTime),  #311 (line in Coconut source)
    UUID: (  #312 (line in Coconut source)
        frozenset([TI.uuidOid,]),  #313 (line in Coconut source)
        lambda text: maybe(Left("Invalid UUID"), Right, fromString(text.decode())))}  #314 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #298 (line in Coconut source)

_UNBOUNDED: dict[T.Any, (_coconut.typing.Tuple[Compat, (_coconut.typing.Callable[[bytes], Either[str, T.Any]])])] = {  #318 (line in Coconut source)
    UTCTime: (frozenset([TI.timestamptzOid,]), parseUTCTimestamp),  #319 (line in Coconut source)
    ZonedTime: (frozenset([TI.timestamptzOid,]), parseZonedTimestamp),  #320 (line in Coconut source)
    LocalTime: (frozenset([TI.timestampOid,]), parseLocalTimestamp),  #321 (line in Coconut source)
    Day: (frozenset([TI.dateOid,]), parseDate)}  #322 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #318 (line in Coconut source)


if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _bytes(f: Field, value: Maybe[bytes]) -> Conversion[bytes]:  #326 (line in Coconut source)
        """The bytes of a bytea, or of text."""  #326 (line in Coconut source)

        if f.typeOid == TI.byteaOid:  #329 (line in Coconut source)
            return _bytea(f, value)  #329 (line in Coconut source)
        return _raw(f, value)  #330 (line in Coconut source)


else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('0 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[bytes]'})  #326 (line in Coconut source)
    def _bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
        """The bytes of a bytea, or of text."""  #326 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #326 (line in Coconut source)
        if not _coconut_match_check_1:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #329 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #329 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_4  #329 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_5  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_1 = True  #329 (line in Coconut source)
            if _coconut_match_check_1:  #329 (line in Coconut source)
                f = _coconut_match_set_name_f  #329 (line in Coconut source)
                value = _coconut_match_set_name_value  #329 (line in Coconut source)
                if f.typeOid == TI.byteaOid:  #329 (line in Coconut source)

                    return _coconut_tail_call_of(_bytea)(f, value)  #329 (line in Coconut source)
                else:  #329 (line in Coconut source)
                    _coconut_match_check_1 = False  #329 (line in Coconut source)

        if not _coconut_match_check_1:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #330 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #330 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_6  #330 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_7  #330 (line in Coconut source)
                if not _coconut_match_kwargs:  #330 (line in Coconut source)
                    _coconut_match_check_1 = True  #330 (line in Coconut source)
            if _coconut_match_check_1:  #330 (line in Coconut source)
                f = _coconut_match_set_name_f  #330 (line in Coconut source)
                value = _coconut_match_set_name_value  #330 (line in Coconut source)

                return _coconut_tail_call_of(_raw)(f, value)  #330 (line in Coconut source)



        if _coconut_match_check_1 is False:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bytes', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)




_raw = _reading(bytes, _NAMES | {TI.unknownOid}, Right)  #333 (line in Coconut source)


if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def _bytea(f: Field, value: Maybe[bytes]) -> Conversion[bytes]:  #336 (line in Coconut source)

        if format_(f) == _BinaryFormat():  #338 (line in Coconut source)
            return _reading(  #338 (line in Coconut source)
                bytes, frozenset([TI.byteaOid,]), Right  #339 (line in Coconut source)
                )(f, value)  #340 (line in Coconut source)
        _coconut_case_f_0 = _coconut_sentinel  #341 (line in Coconut source)
        return _reading(  #341 (line in Coconut source)
            bytes,  #342 (line in Coconut source)
            frozenset([TI.byteaOid,]),  #343 (line in Coconut source)
            lambda text: maybe(Left("unescapeBytea failed"), Right, unescapeBytea(text)))(  #344 (line in Coconut source)
            _coconut_case_f_0, value)  #345 (line in Coconut source)


else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[bytes]'})  #336 (line in Coconut source)
    def _bytea(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
        if not _coconut_match_check_2:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #338 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #338 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_8  #338 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_9  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_2 = True  #338 (line in Coconut source)
            if _coconut_match_check_2:  #338 (line in Coconut source)
                f = _coconut_match_set_name_f  #338 (line in Coconut source)
                value = _coconut_match_set_name_value  #338 (line in Coconut source)
                if format_(f) == _BinaryFormat():  #338 (line in Coconut source)

                    return _coconut_tail_call_of(_reading(  #338 (line in Coconut source)
                        bytes, frozenset([TI.byteaOid,]), Right))(  #339 (line in Coconut source)
                        f, value)  #340 (line in Coconut source)
                else:  #338 (line in Coconut source)
                    _coconut_match_check_2 = False  #338 (line in Coconut source)

        if not _coconut_match_check_2:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #341 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #341 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_10  #341 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_11  #341 (line in Coconut source)
                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                    _coconut_match_check_2 = True  #341 (line in Coconut source)
            if _coconut_match_check_2:  #341 (line in Coconut source)
                f = _coconut_match_set_name_f  #341 (line in Coconut source)
                value = _coconut_match_set_name_value  #341 (line in Coconut source)

                return _coconut_tail_call_of(_reading(  #341 (line in Coconut source)
                    bytes,  #342 (line in Coconut source)
                    frozenset([TI.byteaOid,]),  #343 (line in Coconut source)
                    lambda text: maybe(Left("unescapeBytea failed"), Right, unescapeBytea(text)))  #344 (line in Coconut source)
                    )(f, value)  #345 (line in Coconut source)



        if _coconut_match_check_2 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bytea', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def optionalField(parser: FieldParser[_coconut_typevar_A_3]) -> FieldParser[Maybe[_coconut_typevar_A_3]]:  #348 (line in Coconut source)
    """
    optionalField :: FieldParser a -> FieldParser (Maybe a)
    -- Nothing for a NULL
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(_nullable)(parser, nothing, Just)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalField)  #348 (line in Coconut source)


def _nullable(  #356 (line in Coconut source)
    parser: FieldParser[T.Any],  #357 (line in Coconut source)
    null: T.Any,  #358 (line in Coconut source)
    just: _coconut.typing.Callable[[T.Any], T.Any]=ident  #359 (line in Coconut source)
    ) -> FieldParser[T.Any]:  #360 (line in Coconut source)
    return lambda f, value: Ok(null) if (isinstance)(value, Nothing) else (fmap)(  #361 (line in Coconut source)
        just,  #362 (line in Coconut source)
        parser(f, value))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nullable)  #356 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _null(f: Field, value: Maybe[bytes]) -> Conversion[Null]:  #366 (line in Coconut source)
    if (isinstance)(value, Nothing):  #368 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(Null())  #367 (line in Coconut source)
    return _coconut_tail_call_of(returnError)(ConversionFailed, f, "data is not null", Null)  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null)  #366 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _void(f: Field, _: Maybe[bytes]) -> Conversion[T.Any]:  #373 (line in Coconut source)
    if f.typeOid == TI.voidOid:  #374 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(())  #374 (line in Coconut source)
    return _coconut_tail_call_of(returnError)(Incompatible, f, "", "()")  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_void)  #373 (line in Coconut source)


if TYPE_CHECKING:  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    def _field_parser(origin: T.Any, args: T.Tuple[T.Any, ...]) -> FieldParser[T.Any]:  #377 (line in Coconut source)

        _coconut_case_origin_0 = origin  #379 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromPGField__"):  #382 (line in Coconut source)
            return lambda f, value: method(_coconut_case_origin_0, "__fromPGField__")(f, value, *args)  #383 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #384 (line in Coconut source)
        if _coconut_case_origin_1 in (T.Any, object):  #384 (line in Coconut source)
            return _anything  #384 (line in Coconut source)
        _coconut_case_item_0 = origin  #385 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #385 (line in Coconut source)
        _coconut_case_item_1 = args  #385 (line in Coconut source)
        if _coconut.bool():  #385 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #385 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #385 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #385 (line in Coconut source)
            if _coconut_case_tp_0 in _UNBOUNDED:  #385 (line in Coconut source)
                _coconut_case_oids_0, _coconut_case_read_0 = _UNBOUNDED[_coconut_case_tp_0]  #386 (line in Coconut source)
                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Unbounded[_coconut_case_tp_0]  #387 (line in Coconut source)
                return _reading(_coconut.Annotated['Unbounded[_coconut_case_tp_0]', _coconut_type_expr_0], _coconut_case_oids_0, _coconut_case_read_0)  #387 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #388 (line in Coconut source)
        if _coconut_case_origin_2 in _TEXTS:  #388 (line in Coconut source)
            _coconut_case_oids_1, _coconut_case_read_1 = _TEXTS[_coconut_case_origin_2]  #389 (line in Coconut source)
            return _reading(_coconut_case_origin_2, _coconut_case_oids_1, _coconut_case_read_1)  #390 (line in Coconut source)
        _coconut_case_item_2 = origin  #391 (line in Coconut source)
        if _coconut.bool():  #391 (line in Coconut source)
            return _null  #391 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #392 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_3, int):  #392 (line in Coconut source)
            return _reading(  #392 (line in Coconut source)
                _coconut_case_origin_3, _INT8, _trying(_coconut_base_compose(int, (_coconut_case_origin_3, 0, False))))  #393 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #395 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_4, float):  #395 (line in Coconut source)
            return _reading(  #395 (line in Coconut source)
                _coconut_case_origin_4, _FLOATS, _trying(_coconut_case_origin_4))  #396 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #398 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, str):  #398 (line in Coconut source)
            return _reading(  #398 (line in Coconut source)
                _coconut_case_origin_5, _NAMES, _trying(_coconut_case_origin_5))  #399 (line in Coconut source)
        _coconut_case_item_3 = origin  #401 (line in Coconut source)
        if _coconut.bool():  #401 (line in Coconut source)
            return _bytes  #401 (line in Coconut source)
        _coconut_case_item_4 = origin  #402 (line in Coconut source)
        if _coconut.bool():  #403 (line in Coconut source)
            return lambda f, value: ((fmap)(Binary, _bytea(f, value)))  #403 (line in Coconut source)
        _coconut_case_item_5 = origin  #405 (line in Coconut source)
        if _coconut.bool():  #405 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #405 (line in Coconut source)
            return _case_insensitive  #405 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #406 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_6, Value):  #406 (line in Coconut source)
            return _reading(  #406 (line in Coconut source)
                Value, _JSON, _coconut_partial(eitherDecode, Value))  #407 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_1 = _coconut_sentinel  #409 (line in Coconut source)
        if _coconut_case_origin_7 is Maybe or _coconut_case_origin_7 is Just:  #409 (line in Coconut source)
            return (optionalField(fromField(_coconut_case_args_1[0] if _coconut_case_args_1 else T.Any)))  #410 (line in Coconut source)
        _coconut_case_item_6 = origin  #412 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #412 (line in Coconut source)
        _coconut_case_item_7 = args  #412 (line in Coconut source)
        if _coconut.bool():  #412 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #412 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #412 (line in Coconut source)
            left = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #412 (line in Coconut source)
            right = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #412 (line in Coconut source)
            return _first_that_fits([  #412 (line in Coconut source)
                _mapped(Right, fromField(right)), _mapped(Left, fromField(left))])  #413 (line in Coconut source)
        _coconut_case_item_8 = origin  #415 (line in Coconut source)
        if _coconut.bool():  #415 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #415 (line in Coconut source)
            if type(None) in _coconut_case_args_2:  #415 (line in Coconut source)
                return (_nullable(  #416 (line in Coconut source)
                        _first_that_fits([fromField(tp) for tp in _coconut_case_args_2 if tp is not type(None)]),  #417 (line in Coconut source)
                        None))  #418 (line in Coconut source)
        if _coconut.bool():  #421 (line in Coconut source)
            _coconut_case_args_3 = _coconut_sentinel  #421 (line in Coconut source)
            return _first_that_fits([*map(fromField, _coconut_case_args_3),])  #421 (line in Coconut source)
        _coconut_case_item_9 = origin  #422 (line in Coconut source)
        if _coconut.bool():  #422 (line in Coconut source)
            _coconut_case_args_4 = _coconut_sentinel  #422 (line in Coconut source)
            return pgArrayFieldParser(fromField(_coconut_case_args_4[0] if _coconut_case_args_4 else T.Any))  #422 (line in Coconut source)
        _coconut_case_item_10 = origin  #423 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #423 (line in Coconut source)
        _coconut_case_item_11 = args  #423 (line in Coconut source)
        if _coconut.bool():  #423 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_11) == 0 or _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_11) == 1)  #423 (line in Coconut source)
            return _void  #423 (line in Coconut source)
        _coconut_case_item_12 = origin  #424 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #424 (line in Coconut source)
        _coconut_case_item_13 = args  #424 (line in Coconut source)
        if _coconut.bool():  #424 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #424 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #424 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 2  #424 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #424 (line in Coconut source)
            return _mapped(  #424 (line in Coconut source)
                _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.fromPGArray) if TYPE_CHECKING else _coconut.operator.attrgetter("fromPGArray")), (tuple, 0, False)), pgArrayFieldParser(fromField(_coconut_case_tp_1)))  #425 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_5 = _coconut_sentinel  #427 (line in Coconut source)
        if _coconut_case_origin_8 in (list, _abc.Sequence, _abc.Iterable):  #427 (line in Coconut source)
            return _mapped(((lambda _coconut_obj: _coconut_obj.fromPGArray) if TYPE_CHECKING else _coconut.operator.attrgetter("fromPGArray")), pgArrayFieldParser(fromField(_coconut_case_args_5[0] if _coconut_case_args_5 else T.Any)))  #428 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_6 = _coconut_sentinel  #429 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_9, Wrapper):  #429 (line in Coconut source)
            return _mapped(_coconut_case_origin_9, fromField(*field_types(_coconut_case_origin_9, _coconut_case_args_6).values()))  #430 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #431 (line in Coconut source)
        if _is_enumeration(_coconut_case_origin_10):  #431 (line in Coconut source)
            return _enumeration(_coconut_case_origin_10)  #431 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #432 (line in Coconut source)
        raise TypeError(f"no FromField instance for {_name_of(_coconut_case_origin_11)}")  #433 (line in Coconut source)


else:  #377 (line in Coconut source)
    @_coconut_tco  #377 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'FieldParser[T.Any]'})  #377 (line in Coconut source)
    def _field_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #377 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #377 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #377 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #377 (line in Coconut source)
        if not _coconut_match_check_3:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #379 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #379 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_12  #379 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #379 (line in Coconut source)
                if not _coconut_match_kwargs:  #379 (line in Coconut source)
                    _coconut_match_check_3 = True  #379 (line in Coconut source)
            if _coconut_match_check_3:  #379 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #379 (line in Coconut source)
                args = _coconut_match_set_name_args  #379 (line in Coconut source)
                if (defines)(origin, "__fromPGField__"):  #382 (line in Coconut source)

                    return lambda f, value: method(origin, "__fromPGField__")(f, value, *args)  #383 (line in Coconut source)
                else:  #382 (line in Coconut source)
                    _coconut_match_check_3 = False  #379 (line in Coconut source)

        if not _coconut_match_check_3:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_3 = True  #384 (line in Coconut source)
            if _coconut_match_check_3:  #384 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #384 (line in Coconut source)
                if origin in (T.Any, object):  #384 (line in Coconut source)

                    return _anything  #384 (line in Coconut source)
                else:  #384 (line in Coconut source)
                    _coconut_match_check_3 = False  #384 (line in Coconut source)

        if not _coconut_match_check_3:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 2:  #385 (line in Coconut source)
                if _coconut_match_args[0] == Unbounded:  #385 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #385 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #385 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_14[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_3 = True  #385 (line in Coconut source)
            if _coconut_match_check_3:  #385 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #385 (line in Coconut source)
                if tp in _UNBOUNDED:  #385 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #385 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Unbounded, (tp,) if tp in _UNBOUNDED)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #385 (line in Coconut source)

                    oids, read = _UNBOUNDED[tp]  #386 (line in Coconut source)
                    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and Unbounded[tp]  #387 (line in Coconut source)
                    return _coconut_tail_call_of(_reading)(_coconut.Annotated['Unbounded[tp]', _coconut_type_expr_0], oids, read)  #387 (line in Coconut source)
                else:  #385 (line in Coconut source)
                    _coconut_match_check_3 = False  #385 (line in Coconut source)

        if not _coconut_match_check_3:  #388 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #388 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #388 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #388 (line in Coconut source)
                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                    _coconut_match_check_3 = True  #388 (line in Coconut source)
            if _coconut_match_check_3:  #388 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #388 (line in Coconut source)
                if origin in _TEXTS:  #388 (line in Coconut source)

                    oids, read = _TEXTS[origin]  #389 (line in Coconut source)
                    return _coconut_tail_call_of(_reading)(origin, oids, read)  #390 (line in Coconut source)
                else:  #388 (line in Coconut source)
                    _coconut_match_check_3 = False  #388 (line in Coconut source)

        if not _coconut_match_check_3:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 2:  #391 (line in Coconut source)
                if _coconut_match_args[0] == Null:  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_3 = True  #391 (line in Coconut source)
            if _coconut_match_check_3:  #391 (line in Coconut source)

                return _null  #391 (line in Coconut source)

        if not _coconut_match_check_3:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #392 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_3 = True  #392 (line in Coconut source)
            if _coconut_match_check_3:  #392 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #392 (line in Coconut source)
                if (_is_subclass)(origin, int):  #392 (line in Coconut source)

                    return _coconut_tail_call_of(_reading)(  #392 (line in Coconut source)
                        origin, _INT8, _trying(_coconut_base_compose(int, (origin, 0, False))))  #393 (line in Coconut source)
                else:  #392 (line in Coconut source)
                    _coconut_match_check_3 = False  #392 (line in Coconut source)

        if not _coconut_match_check_3:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_3 = True  #395 (line in Coconut source)
            if _coconut_match_check_3:  #395 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #395 (line in Coconut source)
                if (_is_subclass)(origin, float):  #395 (line in Coconut source)

                    return _coconut_tail_call_of(_reading)(  #395 (line in Coconut source)
                        origin, _FLOATS, _trying(origin))  #396 (line in Coconut source)
                else:  #395 (line in Coconut source)
                    _coconut_match_check_3 = False  #395 (line in Coconut source)

        if not _coconut_match_check_3:  #398 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #398 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #398 (line in Coconut source)
                if not _coconut_match_kwargs:  #398 (line in Coconut source)
                    _coconut_match_check_3 = True  #398 (line in Coconut source)
            if _coconut_match_check_3:  #398 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #398 (line in Coconut source)
                if (_is_subclass)(origin, str):  #398 (line in Coconut source)

                    return _coconut_tail_call_of(_reading)(  #398 (line in Coconut source)
                        origin, _NAMES, _trying(origin))  #399 (line in Coconut source)
                else:  #398 (line in Coconut source)
                    _coconut_match_check_3 = False  #398 (line in Coconut source)

        if not _coconut_match_check_3:  #401 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #401 (line in Coconut source)
            if _coconut_match_args_len == 2:  #401 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #401 (line in Coconut source)
                    if not _coconut_match_kwargs:  #401 (line in Coconut source)
                        _coconut_match_check_3 = True  #401 (line in Coconut source)
            if _coconut_match_check_3:  #401 (line in Coconut source)

                return _bytes  #401 (line in Coconut source)

        if not _coconut_match_check_3:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 2:  #402 (line in Coconut source)
                if _coconut_match_args[0] == Binary:  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_3 = True  #402 (line in Coconut source)
            if _coconut_match_check_3:  #402 (line in Coconut source)

                return lambda f, value: ((fmap)(Binary, _bytea(f, value)))  #403 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                if _coconut_match_args[0] == CI:  #405 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #405 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_15  #405 (line in Coconut source)
                    if not _coconut_match_kwargs:  #405 (line in Coconut source)
                        _coconut_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)
                args = _coconut_match_set_name_args  #405 (line in Coconut source)

                return _case_insensitive  #405 (line in Coconut source)

        if not _coconut_match_check_3:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #406 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_3 = True  #406 (line in Coconut source)
            if _coconut_match_check_3:  #406 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #406 (line in Coconut source)
                if (_is_subclass)(origin, Value):  #406 (line in Coconut source)

                    return _coconut_tail_call_of(_reading)(  #406 (line in Coconut source)
                        Value, _JSON, _coconut_partial(eitherDecode, Value))  #407 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    _coconut_match_check_3 = False  #406 (line in Coconut source)

        if not _coconut_match_check_3:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #409 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #409 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_16  #409 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_17  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_3 = True  #409 (line in Coconut source)
            if _coconut_match_check_3:  #409 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #409 (line in Coconut source)
                args = _coconut_match_set_name_args  #409 (line in Coconut source)
                if origin is Maybe or origin is Just:  #409 (line in Coconut source)

                    return _coconut_tail_call_of(optionalField)(fromField(args[0] if args else T.Any))  #410 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    _coconut_match_check_3 = False  #409 (line in Coconut source)

        if not _coconut_match_check_3:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 2:  #412 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #412 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #412 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #412 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_18[0]  #412 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_18[1]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_3 = True  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                left = _coconut_match_set_name_left  #412 (line in Coconut source)
                right = _coconut_match_set_name_right  #412 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #412 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Either, (left, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #412 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)([  #412 (line in Coconut source)
                    _mapped(Right, fromField(right)), _mapped(Left, fromField(left))])  #413 (line in Coconut source)

        if not _coconut_match_check_3:  #415 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #415 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #415 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #415 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #415 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_19  #415 (line in Coconut source)
                    if not _coconut_match_kwargs:  #415 (line in Coconut source)
                        _coconut_match_check_3 = True  #415 (line in Coconut source)
            if _coconut_match_check_3:  #415 (line in Coconut source)
                args = _coconut_match_set_name_args  #415 (line in Coconut source)
                if type(None) in args:  #415 (line in Coconut source)

                    return _coconut_tail_call_of(_nullable)(  #416 (line in Coconut source)
                            _first_that_fits([fromField(tp) for tp in args if tp is not type(None)]),  #417 (line in Coconut source)
                            None)  #418 (line in Coconut source)
                else:  #415 (line in Coconut source)
                    _coconut_match_check_3 = False  #415 (line in Coconut source)

        if not _coconut_match_check_3:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #421 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #421 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_20  #421 (line in Coconut source)
                    if not _coconut_match_kwargs:  #421 (line in Coconut source)
                        _coconut_match_check_3 = True  #421 (line in Coconut source)
            if _coconut_match_check_3:  #421 (line in Coconut source)
                args = _coconut_match_set_name_args  #421 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)([*map(fromField, args),])  #421 (line in Coconut source)

        if not _coconut_match_check_3:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #422 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                if _coconut_match_args[0] == PGArray:  #422 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #422 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_21  #422 (line in Coconut source)
                    if not _coconut_match_kwargs:  #422 (line in Coconut source)
                        _coconut_match_check_3 = True  #422 (line in Coconut source)
            if _coconut_match_check_3:  #422 (line in Coconut source)
                args = _coconut_match_set_name_args  #422 (line in Coconut source)

                return _coconut_tail_call_of(pgArrayFieldParser)(fromField(args[0] if args else T.Any))  #422 (line in Coconut source)

        if not _coconut_match_check_3:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 2:  #423 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #423 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #423 (line in Coconut source)
                    if not _coconut_match_kwargs:  #423 (line in Coconut source)
                        _coconut_match_check_3 = True  #423 (line in Coconut source)
            _coconut_match_temp_23 = False  #423 (line in Coconut source)
            _coconut_match_temp_24 = False  #423 (line in Coconut source)
            if _coconut_match_check_3:  #423 (line in Coconut source)
                _coconut_match_check_3 = False  #423 (line in Coconut source)
                if not _coconut_match_check_3:  #423 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 0):  #423 (line in Coconut source)
                        _coconut_match_check_3 = True  #423 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #423 (line in Coconut source)
                        _coconut_match_temp_23 = True  #423 (line in Coconut source)

                if not _coconut_match_check_3:  #423 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_22  #423 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 1):  #423 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #423 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 0):  #423 (line in Coconut source)
                            _coconut_match_check_3 = True  #423 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #423 (line in Coconut source)
                        _coconut_match_temp_24 = True  #423 (line in Coconut source)

            if _coconut_match_check_3:  #423 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (_coconut_match_temp_23 or _coconut_match_temp_24):  #423 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (() | ((),)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #423 (line in Coconut source)

                return _void  #423 (line in Coconut source)

        if not _coconut_match_check_3:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 2:  #424 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #424 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1]  #424 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 2):  #424 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_27[0]  #424 (line in Coconut source)
                        if _coconut_match_temp_27[1] == ...:  #424 (line in Coconut source)
                            if not _coconut_match_kwargs:  #424 (line in Coconut source)
                                _coconut_match_check_3 = True  #424 (line in Coconut source)
            if _coconut_match_check_3:  #424 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #424 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #424 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==...))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #424 (line in Coconut source)

                return _coconut_tail_call_of(_mapped)(  #424 (line in Coconut source)
                    _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.fromPGArray) if TYPE_CHECKING else _coconut.operator.attrgetter("fromPGArray")), (tuple, 0, False)), pgArrayFieldParser(fromField(tp)))  #425 (line in Coconut source)

        if not _coconut_match_check_3:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #427 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #427 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #427 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_28  #427 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_29  #427 (line in Coconut source)
                if not _coconut_match_kwargs:  #427 (line in Coconut source)
                    _coconut_match_check_3 = True  #427 (line in Coconut source)
            if _coconut_match_check_3:  #427 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #427 (line in Coconut source)
                args = _coconut_match_set_name_args  #427 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #427 (line in Coconut source)

                    return _coconut_tail_call_of(_mapped)(((lambda _coconut_obj: _coconut_obj.fromPGArray) if TYPE_CHECKING else _coconut.operator.attrgetter("fromPGArray")), pgArrayFieldParser(fromField(args[0] if args else T.Any)))  #428 (line in Coconut source)
                else:  #427 (line in Coconut source)
                    _coconut_match_check_3 = False  #427 (line in Coconut source)

        if not _coconut_match_check_3:  #429 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #429 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #429 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #429 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #429 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_30  #429 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_31  #429 (line in Coconut source)
                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                    _coconut_match_check_3 = True  #429 (line in Coconut source)
            if _coconut_match_check_3:  #429 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #429 (line in Coconut source)
                args = _coconut_match_set_name_args  #429 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #429 (line in Coconut source)

                    return _coconut_tail_call_of(_mapped)(origin, fromField(*field_types(origin, args).values()))  #430 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    _coconut_match_check_3 = False  #429 (line in Coconut source)

        if not _coconut_match_check_3:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #431 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #431 (line in Coconut source)
                if not _coconut_match_kwargs:  #431 (line in Coconut source)
                    _coconut_match_check_3 = True  #431 (line in Coconut source)
            if _coconut_match_check_3:  #431 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #431 (line in Coconut source)
                if _is_enumeration(origin):  #431 (line in Coconut source)

                    return _coconut_tail_call_of(_enumeration)(origin)  #431 (line in Coconut source)
                else:  #431 (line in Coconut source)
                    _coconut_match_check_3 = False  #431 (line in Coconut source)

        if not _coconut_match_check_3:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #432 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #432 (line in Coconut source)
                if not _coconut_match_kwargs:  #432 (line in Coconut source)
                    _coconut_match_check_3 = True  #432 (line in Coconut source)
            if _coconut_match_check_3:  #432 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #432 (line in Coconut source)

                raise TypeError(f"no FromField instance for {_name_of(origin)}")  #433 (line in Coconut source)



        if _coconut_match_check_3 is False:  #377 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field_parser', _coconut_match_args, _coconut_match_kwargs)  #377 (line in Coconut source)




def _mapped(func: _coconut.typing.Callable[[T.Any], T.Any], parser: FieldParser[T.Any]) -> FieldParser[T.Any]:  #436 (line in Coconut source)
    return lambda f, value: (fmap)(func, parser(f, value))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #436 (line in Coconut source)


def _first_that_fits(parsers: T.List[FieldParser[T.Any]]) -> FieldParser[T.Any]:  #440 (line in Coconut source)
    return lambda f, value: reduce(  #441 (line in Coconut source)
        lambda found, parser: found if (isinstance)(found, Ok) else found.__alt__(  #442 (line in Coconut source)
            parser(f, value)),  #443 (line in Coconut source)
        parsers,  #445 (line in Coconut source)
        Errors([]))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #440 (line in Coconut source)


if TYPE_CHECKING:  #450 (line in Coconut source)
    @_coconut_tco  #450 (line in Coconut source)
    def _case_insensitive(f: Field, value: Maybe[bytes]) -> Conversion[CI[str]]:  #450 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #450 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(value, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #450 (line in Coconut source)
                pass  #450 (line in Coconut source)
            else:  #450 (line in Coconut source)
                _coconut.match_must_be_total(value)  #450 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #453 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        if typename(f) != "citext":  #452 (line in Coconut source)
            return returnError(Incompatible, f, "", CI)  #452 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #453 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_1):  #453 (line in Coconut source)
            _coconut_case_f_1 = _coconut_sentinel  #453 (line in Coconut source)
            return returnError(UnexpectedNull, _coconut_case_f_1, "", CI)  #453 (line in Coconut source)
        if _coconut.isinstance(value, Just):  #454 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #454 (line in Coconut source)
            return Ok(mk(text.decode()))  #454 (line in Coconut source)


        raise _coconut.NotImplementedError  #450 (line in Coconut source)
else:  #450 (line in Coconut source)
    @_coconut_tco  #450 (line in Coconut source)
    @_coconut_match_params('2 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[CI[str]]'})  #450 (line in Coconut source)
    def _case_insensitive(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #450 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #450 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #450 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #450 (line in Coconut source)
        if not _coconut_match_check_4:  #452 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #452 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_4 = True  #452 (line in Coconut source)
            if _coconut_match_check_4:  #452 (line in Coconut source)
                f = _coconut_match_set_name_f  #452 (line in Coconut source)
                if typename(f) != "citext":  #452 (line in Coconut source)

                    return _coconut_tail_call_of(returnError)(Incompatible, f, "", CI)  #452 (line in Coconut source)
                else:  #452 (line in Coconut source)
                    _coconut_match_check_4 = False  #452 (line in Coconut source)

        if not _coconut_match_check_4:  #453 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #453 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #453 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #453 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #453 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #453 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #453 (line in Coconut source)
                        if not _coconut_match_kwargs:  #453 (line in Coconut source)
                            _coconut_match_check_4 = True  #453 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #453 (line in Coconut source)
                        _coconut_match_check_4 = None  #453 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_32, Nothing, 'Nothing', 0, ())  #453 (line in Coconut source)
            if _coconut_match_check_4:  #453 (line in Coconut source)
                f = _coconut_match_set_name_f  #453 (line in Coconut source)

                return _coconut_tail_call_of(returnError)(UnexpectedNull, f, "", CI)  #453 (line in Coconut source)

        if not _coconut_match_check_4:  #454 (line in Coconut source)
            if _coconut_match_args_len == 2:  #454 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #454 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #454 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut_matched_fields  #454 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #454 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_35[0]  #454 (line in Coconut source)
                        if not _coconut_match_kwargs:  #454 (line in Coconut source)
                            _coconut_match_check_4 = True  #454 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #454 (line in Coconut source)
                        _coconut_match_check_4 = None  #454 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, Just, 'Just', 1, ())  #454 (line in Coconut source)
            if _coconut_match_check_4:  #454 (line in Coconut source)
                text = _coconut_match_set_name_text  #454 (line in Coconut source)

                return _coconut_tail_call_of(Ok)(mk(text.decode()))  #454 (line in Coconut source)



        if not _coconut_match_check_4:  #450 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _case_insensitive', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_1)  #450 (line in Coconut source)




def _enumeration(origin: T.Any) -> FieldParser[T.Any]:  #457 (line in Coconut source)
    """A constructor without fields, by its name, from text or an enum."""  #458 (line in Coconut source)
    constructors = {tp.__name__.encode(): tp for tp in _variants(origin)}  #459 (line in Coconut source)

    if TYPE_CHECKING:  #461 (line in Coconut source)
        @_coconut_tco  #461 (line in Coconut source)
        def parse(f: Field, value: Maybe[bytes]) -> Conversion[T.Any]:  #461 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #461 (line in Coconut source)
                if _coconut.isinstance(value, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(value, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #461 (line in Coconut source)
                    pass  #461 (line in Coconut source)
                else:  #461 (line in Coconut source)
                    _coconut.match_must_be_total(value)  #461 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #465 (line in Coconut source)
            _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
            _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #467 (line in Coconut source)
            if f.typeOid not in _NAMES and typeInfo(f).typcategory != "E":  #463 (line in Coconut source)
                return returnError(Incompatible, f, "types incompatible", origin)  #464 (line in Coconut source)
            _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #465 (line in Coconut source)
            if _coconut.is_instance(value, _coconut_case_instance_2):  #465 (line in Coconut source)
                return returnError(UnexpectedNull, f, "", origin)  #465 (line in Coconut source)
            if _coconut.isinstance(value, Just):  #466 (line in Coconut source)
                _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #466 (line in Coconut source)
                if _coconut_case_text_0 in constructors:  #466 (line in Coconut source)
                    return Ok(constructors[_coconut_case_text_0]())  #466 (line in Coconut source)
            if _coconut.isinstance(value, Just):  #467 (line in Coconut source)
                _coconut_case_f_2 = _coconut_case_text_1 = _coconut_sentinel  #467 (line in Coconut source)
                return returnError(  #468 (line in Coconut source)
                    ConversionFailed, _coconut_case_f_2, f"not a {_name_of(origin)}: {_coconut_case_text_1.decode()}", origin)  #469 (line in Coconut source)

            raise _coconut.NotImplementedError  #461 (line in Coconut source)
    else:  #461 (line in Coconut source)
        @_coconut_tco  #461 (line in Coconut source)
        @_coconut_match_params('2 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[T.Any]'}, closure={"Field": lambda: Field, "Maybe": lambda: Maybe, "bytes": lambda: bytes, "Conversion": lambda: Conversion, "T": lambda: T})  #461 (line in Coconut source)
        def parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #461 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #461 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #461 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #461 (line in Coconut source)
            if not TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_sentinel  #461 (line in Coconut source)
            if not _coconut_match_check_5:  #463 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #463 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #463 (line in Coconut source)
                    if not _coconut_match_kwargs:  #463 (line in Coconut source)
                        _coconut_match_check_5 = True  #463 (line in Coconut source)
                if _coconut_match_check_5:  #463 (line in Coconut source)
                    f = _coconut_match_set_name_f  #463 (line in Coconut source)
                    if f.typeOid not in _NAMES and typeInfo(f).typcategory != "E":  #463 (line in Coconut source)

                        return _coconut_tail_call_of(returnError)(Incompatible, f, "types incompatible", origin)  #464 (line in Coconut source)
                    else:  #463 (line in Coconut source)
                        _coconut_match_check_5 = False  #463 (line in Coconut source)

            if not _coconut_match_check_5:  #465 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #465 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #465 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1]  #465 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #465 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #465 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #465 (line in Coconut source)
                            if not _coconut_match_kwargs:  #465 (line in Coconut source)
                                _coconut_match_check_5 = True  #465 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #465 (line in Coconut source)
                            _coconut_match_check_5 = None  #465 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_37, Nothing, 'Nothing', 0, ())  #465 (line in Coconut source)
                if _coconut_match_check_5:  #465 (line in Coconut source)
                    f = _coconut_match_set_name_f  #465 (line in Coconut source)

                    return _coconut_tail_call_of(returnError)(UnexpectedNull, f, "", origin)  #465 (line in Coconut source)

            if not _coconut_match_check_5:  #466 (line in Coconut source)
                if _coconut_match_args_len == 2:  #466 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #466 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #466 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #466 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_36[0]  #466 (line in Coconut source)
                            if not _coconut_match_kwargs:  #466 (line in Coconut source)
                                _coconut_match_check_5 = True  #466 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #466 (line in Coconut source)
                            _coconut_match_check_5 = None  #466 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #466 (line in Coconut source)
                if _coconut_match_check_5:  #466 (line in Coconut source)
                    text = _coconut_match_set_name_text  #466 (line in Coconut source)
                    if text in constructors:  #466 (line in Coconut source)

                        return _coconut_tail_call_of(Ok)(constructors[text]())  #466 (line in Coconut source)
                    else:  #466 (line in Coconut source)
                        _coconut_match_check_5 = False  #466 (line in Coconut source)

            if not _coconut_match_check_5:  #467 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("f" not in _coconut_match_kwargs):  #467 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_args[0]  #467 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1]  #467 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_36 is _coconut_match_temp_40 or _coconut.isinstance(_coconut_match_temp_40, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #467 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_36 is not _coconut_match_temp_40 else _coconut_match_temp_40  # type: _coconut_matched_fields  #467 (line in Coconut source)
                        if _coconut_match_temp_41 is not None:  #467 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_41[0]  #467 (line in Coconut source)
                            if not _coconut_match_kwargs:  #467 (line in Coconut source)
                                _coconut_match_check_5 = True  #467 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #467 (line in Coconut source)
                            _coconut_match_check_5 = None  #467 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_40, Just, 'Just', 1, ())  #467 (line in Coconut source)
                if _coconut_match_check_5:  #467 (line in Coconut source)
                    f = _coconut_match_set_name_f  #467 (line in Coconut source)
                    text = _coconut_match_set_name_text  #467 (line in Coconut source)

                    return _coconut_tail_call_of(returnError)(  #468 (line in Coconut source)
                        ConversionFailed, f, f"not a {_name_of(origin)}: {text.decode()}", origin)  #469 (line in Coconut source)


            if not _coconut_match_check_5:  #461 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def parse', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #461 (line in Coconut source)




    return parse  #472 (line in Coconut source)


# Arrays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enumeration)  #457 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #478 (line in Coconut source)

def pgArrayFieldParser(parser: FieldParser[_coconut_typevar_A_4]) -> FieldParser[PGArray[_coconut_typevar_A_4]]:  #478 (line in Coconut source)
    """
    pgArrayFieldParser :: Typeable a => FieldParser a -> FieldParser (PGArray a)
    -- of an array whose elements are converted with parser
    """  #482 (line in Coconut source)

    if TYPE_CHECKING:  #484 (line in Coconut source)
        @_coconut_tco  #484 (line in Coconut source)
        def parse(f: Field, value: Maybe[bytes]) -> Conversion[PGArray[_coconut_typevar_A_4]]:  #484 (line in Coconut source)

            _coconut_case_match_to_0 = (typeInfo(f), value)  #485 (line in Coconut source)
            if not TYPE_CHECKING:  #488 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_sentinel  #488 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #488 (line in Coconut source)
            if not TYPE_CHECKING:  #488 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #488 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #488 (line in Coconut source)
                if TYPE_CHECKING:  #488 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #488 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #488 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #488 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_case_match_to_0[0]  #488 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_case_match_to_0[1]  #488 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_43, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))) and (_coconut.isinstance(_coconut_match_temp_44, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #488 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_43, Array, 'Array', 5)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                        if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_45 is not None):  #488 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #488 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #488 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Array(_, _, _, _, _), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #488 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #488 (line in Coconut source)
                return returnError(UnexpectedNull, f, "", PGArray)  #489 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #490 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #490 (line in Coconut source)
                    if TYPE_CHECKING:  #490 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #490 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #490 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut.unmatched  #490 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut.unmatched  #490 (line in Coconut source)
                        element = _coconut.unmatched  #490 (line in Coconut source)
                        text = _coconut.unmatched  #490 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #490 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_case_match_to_0[0]  #490 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_case_match_to_0[1]  #490 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_match_temp_42 is _coconut_match_temp_46 or _coconut.isinstance(_coconut_match_temp_46, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)))) and (_coconut.isinstance(_coconut_match_temp_47, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #490 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Array, 'Array', 5) if TYPE_CHECKING or _coconut_match_temp_42 is not _coconut_match_temp_46 else _coconut_match_temp_46  # type: _coconut_matched_fields  #490 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #490 (line in Coconut source)
                            if (_coconut_match_temp_48 is not None) and (_coconut_match_temp_49 is not None):  #490 (line in Coconut source)
                                _coconut_match_set_name_element = _coconut_match_temp_48[4]  #490 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_49[0]  #490 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #490 (line in Coconut source)
                    if _coconut_case_match_check_0:  #490 (line in Coconut source)
                        element = _coconut_match_set_name_element  #490 (line in Coconut source)
                        text = _coconut_match_set_name_text  #490 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #490 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Array(_, _, _, _, element), Just(text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #490 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #490 (line in Coconut source)
                    @_coconut_tco  #491 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #491 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
                        if TYPE_CHECKING:  #491 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut.unmatched  #491 (line in Coconut source)
                            items = _coconut.unmatched  #493 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #491 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[0]  #491 (line in Coconut source)
                        if not (  #491 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_50, _Array if TYPE_CHECKING or _coconut_type(_Array) is _coconut_type else _coconut_checkable(_Array))):  #493 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, _Array, '_Array', 1)  # type: _coconut_matched_fields  #491 (line in Coconut source)
                        if _coconut_match_temp_51 is None:  #491 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_50, _Array, '_Array', 1, ()))  #491 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_51[0]  #491 (line in Coconut source)
                        if _coconut_match_kwargs:  #491 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)
                        items = _coconut_match_set_name_items  #491 (line in Coconut source)
                        return _coconut_tail_call_of(_converted)(parser, f, element, items)  #493 (line in Coconut source)

                    return either(  #491 (line in Coconut source)
                        lambda msg: returnError(ConversionFailed, f, msg, PGArray),  #492 (line in Coconut source)
                        (_coconut_lambda_0),  #493 (line in Coconut source)
                        arrayFormat(element.typdelim, text))  #494 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #496 (line in Coconut source)
                return returnError(Incompatible, f, "not an array", PGArray)  #497 (line in Coconut source)


            return None  #486 (line in Coconut source)
    else:  #484 (line in Coconut source)
        @_coconut_tco  #484 (line in Coconut source)
        @_coconut_match_params('0 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[PGArray[_coconut_typevar_A_4]]'}, closure={"Field": lambda: Field, "Maybe": lambda: Maybe, "bytes": lambda: bytes, "Conversion": lambda: Conversion, "PGArray": lambda: PGArray, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4})  #484 (line in Coconut source)
        def parse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #484 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #484 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #484 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #484 (line in Coconut source)
            if not _coconut_match_check_6:  #486 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #486 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #486 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_52  #486 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_53  #486 (line in Coconut source)
                    if not _coconut_match_kwargs:  #486 (line in Coconut source)
                        _coconut_match_check_6 = True  #486 (line in Coconut source)
                if _coconut_match_check_6:  #486 (line in Coconut source)
                    f = _coconut_match_set_name_f  #486 (line in Coconut source)
                    value = _coconut_match_set_name_value  #486 (line in Coconut source)

                    _coconut_case_match_to_0 = (typeInfo(f), value)  #487 (line in Coconut source)
                    if not TYPE_CHECKING:  #488 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_sentinel  #488 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #488 (line in Coconut source)
                    if not TYPE_CHECKING:  #488 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #488 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #488 (line in Coconut source)
                        if TYPE_CHECKING:  #488 (line in Coconut source)
                            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #488 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #488 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #488 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_case_match_to_0[0]  #488 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_case_match_to_0[1]  #488 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_43, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array))) and (_coconut.isinstance(_coconut_match_temp_44, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #488 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_43, Array, 'Array', 5)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                                if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_45 is not None):  #488 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #488 (line in Coconut source)
                        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #488 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Array(_, _, _, _, _), Nothing())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #488 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #488 (line in Coconut source)
                        return _coconut_tail_call_of(returnError)(UnexpectedNull, f, "", PGArray)  #489 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #490 (line in Coconut source)
                        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #490 (line in Coconut source)
                            if TYPE_CHECKING:  #490 (line in Coconut source)
                                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #490 (line in Coconut source)
                                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #490 (line in Coconut source)
                                _coconut_match_set_name_element = _coconut.unmatched  #490 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut.unmatched  #490 (line in Coconut source)
                                element = _coconut.unmatched  #490 (line in Coconut source)
                                text = _coconut.unmatched  #490 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #490 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_case_match_to_0[0]  #490 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_case_match_to_0[1]  #490 (line in Coconut source)
                                if ((not TYPE_CHECKING and _coconut_match_temp_42 is _coconut_match_temp_46 or _coconut.isinstance(_coconut_match_temp_46, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)))) and (_coconut.isinstance(_coconut_match_temp_47, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #490 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, Array, 'Array', 5) if TYPE_CHECKING or _coconut_match_temp_42 is not _coconut_match_temp_46 else _coconut_match_temp_46  # type: _coconut_matched_fields  #490 (line in Coconut source)
                                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, Just, 'Just', 1)  # type: _coconut_matched_fields  #490 (line in Coconut source)
                                    if (_coconut_match_temp_48 is not None) and (_coconut_match_temp_49 is not None):  #490 (line in Coconut source)
                                        _coconut_match_set_name_element = _coconut_match_temp_48[4]  #490 (line in Coconut source)
                                        _coconut_match_set_name_text = _coconut_match_temp_49[0]  #490 (line in Coconut source)
                                        _coconut_case_match_check_0 = True  #490 (line in Coconut source)
                            if _coconut_case_match_check_0:  #490 (line in Coconut source)
                                element = _coconut_match_set_name_element  #490 (line in Coconut source)
                                text = _coconut_match_set_name_text  #490 (line in Coconut source)
                            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #490 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Array(_, _, _, _, element), Just(text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #490 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #490 (line in Coconut source)
                            @_coconut_tco  #491 (line in Coconut source)
                            @_coconut_match_params('1 _coconut_match_arg_0')  #491 (line in Coconut source)
                            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
                                if TYPE_CHECKING:  #491 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut.unmatched  #491 (line in Coconut source)
                                    items = _coconut.unmatched  #493 (line in Coconut source)
                                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

                                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
                                if not (_coconut_match_args_len == 1):  #491 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_args[0]  #491 (line in Coconut source)
                                if not (  #491 (line in Coconut source)
                                    _coconut.isinstance(_coconut_match_temp_50, _Array if TYPE_CHECKING or _coconut_type(_Array) is _coconut_type else _coconut_checkable(_Array))):  #493 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, _Array, '_Array', 1)  # type: _coconut_matched_fields  #491 (line in Coconut source)
                                if _coconut_match_temp_51 is None:  #491 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_50, _Array, '_Array', 1, ()))  #491 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_51[0]  #491 (line in Coconut source)
                                if _coconut_match_kwargs:  #491 (line in Coconut source)
                                    raise _coconut_FunctionMatchError('def (_Array(items))', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)
                                items = _coconut_match_set_name_items  #491 (line in Coconut source)
                                return _coconut_tail_call_of(_converted)(parser, f, element, items)  #493 (line in Coconut source)

                            return _coconut_tail_call_of(either)(  #491 (line in Coconut source)
                                lambda msg: returnError(ConversionFailed, f, msg, PGArray),  #492 (line in Coconut source)
                                (_coconut_lambda_0),  #493 (line in Coconut source)
                                arrayFormat(element.typdelim, text))  #494 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #496 (line in Coconut source)
                        return _coconut_tail_call_of(returnError)(Incompatible, f, "not an array", PGArray)  #497 (line in Coconut source)


            if _coconut_match_check_6 is False:  #484 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def parse', _coconut_match_args, _coconut_match_kwargs)  #484 (line in Coconut source)




    return parse  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pgArrayFieldParser)  #478 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def _converted(  #502 (line in Coconut source)
    parser: FieldParser[T.Any],  #503 (line in Coconut source)
    f: Field,  #504 (line in Coconut source)
    element: TypeInfo,  #505 (line in Coconut source)
    items: _coconut.typing.Sequence[ArrayFormat]  #506 (line in Coconut source)
    ) -> Conversion[T.Any]:  #507 (line in Coconut source)
    """An array's elements, up to the first that isn't one."""  #508 (line in Coconut source)
    of_element = f._replace(typeOid=element.typoid)  #509 (line in Coconut source)
    results: T.List[T.Any] = [  #510 (line in Coconut source)
        # (an array in an array has the same type as it)
        parser(  #512 (line in Coconut source)
            f if (isinstance)(item, _Array) else of_element,  #513 (line in Coconut source)
            nothing if item == _Plain(b"NULL") else Just(fmt(element.typdelim, item)))  #514 (line in Coconut source)
        for item in items]  #516 (line in Coconut source)
    failed = [result for result in results if (isinstance)(result, Errors)]  #518 (line in Coconut source)
    if failed:  #519 (line in Coconut source)
        return failed[0]  #519 (line in Coconut source)
    return _coconut_tail_call_of(Ok)(PGArray([result.x for result in results]))  #519 (line in Coconut source)


# JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #502 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def fromFieldJSONByteString(f: Field, value: Maybe[bytes]) -> Conversion[bytes]:  #525 (line in Coconut source)
    """
    fromFieldJSONByteString :: Field -> Maybe ByteString -> Conversion ByteString
    -- the text of a json or a jsonb
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(_reading(Value, _JSON, Right))(f, value)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFieldJSONByteString)  #525 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def fromJSONField(tp: T.Any) -> FieldParser[T.Any]:  #533 (line in Coconut source)
    """
    fromJSONField :: (FromJSON a, Typeable a) => FieldParser a
    -- from JSON, as Data.Aeson does it
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(  #538 (line in Coconut source)
        tp,  #539 (line in Coconut source)
        _JSON,  #540 (line in Coconut source)
        lambda text: either(  #541 (line in Coconut source)
            lambda msg: Left(f"JSON decoding error: {msg}"), Right, eitherDecode(tp, text)))  #542 (line in Coconut source)


# Anything:


#: the type that each of the database's is, for T.Any
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSONField)  #533 (line in Coconut source)


_USUAL: dict[Oid, T.Any] = {  #551 (line in Coconut source)
    TI.boolOid: bool,  #552 (line in Coconut source)
    TI.int2Oid: int,  #553 (line in Coconut source)
    TI.int4Oid: int,  #554 (line in Coconut source)
    TI.int8Oid: int,  #555 (line in Coconut source)
    TI.oidOid: Oid,  #556 (line in Coconut source)
    TI.float4Oid: float,  #557 (line in Coconut source)
    TI.float8Oid: float,  #558 (line in Coconut source)
    TI.numericOid: Scientific,  #559 (line in Coconut source)
    TI.byteaOid: bytes,  #560 (line in Coconut source)
    TI.timestamptzOid: Unbounded[UTCTime],  #561 (line in Coconut source)
    TI.timestampOid: Unbounded[LocalTime],  #562 (line in Coconut source)
    TI.dateOid: Unbounded[Day],  #563 (line in Coconut source)
    TI.timeOid: TimeOfDay,  #564 (line in Coconut source)
    TI.intervalOid: CalendarDiffTime,  #565 (line in Coconut source)
    TI.uuidOid: UUID,  #566 (line in Coconut source)
    TI.jsonOid: Value,  #567 (line in Coconut source)
    TI.jsonbOid: Value,  #568 (line in Coconut source)
    TI.voidOid: T.Tuple[()]}  #569 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #551 (line in Coconut source)


if TYPE_CHECKING:  #573 (line in Coconut source)
    @_coconut_tco  #573 (line in Coconut source)
    def _anything(f: Field, value: Maybe[bytes]) -> Conversion[T.Any]:  #573 (line in Coconut source)
        """What a column usually is, or its text, or None."""  #573 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #573 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(value, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #573 (line in Coconut source)
                pass  #573 (line in Coconut source)
            else:  #573 (line in Coconut source)
                _coconut.match_must_be_total(value)  #573 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #576 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #581 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_3):  #576 (line in Coconut source)
            return Ok(None)  #576 (line in Coconut source)
        if f.typeOid in _USUAL:  #577 (line in Coconut source)
            return ((fmap)(_finite, fromField(_USUAL[f.typeOid])(f, value)))  #578 (line in Coconut source)
        if (isinstance)(typeInfo(f), Array):  #580 (line in Coconut source)
            return fromField(T.List[T.Any])(f, value)  #580 (line in Coconut source)
        if _coconut.isinstance(value, Just):  #581 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #581 (line in Coconut source)
            return Ok(text.decode("utf-8", "replace"))  #581 (line in Coconut source)


        raise _coconut.NotImplementedError  #573 (line in Coconut source)
else:  #573 (line in Coconut source)
    @_coconut_tco  #573 (line in Coconut source)
    @_coconut_match_params('0 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[T.Any]'})  #573 (line in Coconut source)
    def _anything(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #573 (line in Coconut source)
        """What a column usually is, or its text, or None."""  #573 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #573 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #573 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #573 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #573 (line in Coconut source)
        if not _coconut_match_check_7:  #576 (line in Coconut source)
            if _coconut_match_args_len == 2:  #576 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #576 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #576 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #576 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #576 (line in Coconut source)
                        if not _coconut_match_kwargs:  #576 (line in Coconut source)
                            _coconut_match_check_7 = True  #576 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #576 (line in Coconut source)
                        _coconut_match_check_7 = None  #576 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_54, Nothing, 'Nothing', 0, ())  #576 (line in Coconut source)
            if _coconut_match_check_7:  #576 (line in Coconut source)

                return _coconut_tail_call_of(Ok)(None)  #576 (line in Coconut source)

        if not _coconut_match_check_7:  #577 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #577 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #577 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #577 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #577 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_56  #577 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_57  #577 (line in Coconut source)
                if not _coconut_match_kwargs:  #577 (line in Coconut source)
                    _coconut_match_check_7 = True  #577 (line in Coconut source)
            if _coconut_match_check_7:  #577 (line in Coconut source)
                f = _coconut_match_set_name_f  #577 (line in Coconut source)
                value = _coconut_match_set_name_value  #577 (line in Coconut source)
                if f.typeOid in _USUAL:  #577 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(_finite, fromField(_USUAL[f.typeOid])(f, value))  #578 (line in Coconut source)
                else:  #577 (line in Coconut source)
                    _coconut_match_check_7 = False  #577 (line in Coconut source)

        if not _coconut_match_check_7:  #580 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #580 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #580 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #580 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #580 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_58  #580 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_59  #580 (line in Coconut source)
                if not _coconut_match_kwargs:  #580 (line in Coconut source)
                    _coconut_match_check_7 = True  #580 (line in Coconut source)
            if _coconut_match_check_7:  #580 (line in Coconut source)
                f = _coconut_match_set_name_f  #580 (line in Coconut source)
                value = _coconut_match_set_name_value  #580 (line in Coconut source)
                if (isinstance)(typeInfo(f), Array):  #580 (line in Coconut source)

                    return _coconut_tail_call_of(fromField(T.List[T.Any]))(f, value)  #580 (line in Coconut source)
                else:  #580 (line in Coconut source)
                    _coconut_match_check_7 = False  #580 (line in Coconut source)

        if not _coconut_match_check_7:  #581 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #581 (line in Coconut source)
            if _coconut_match_args_len == 2:  #581 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #581 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Just, 'Just', 1)  # type: _coconut_matched_fields  #581 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #581 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_61[0]  #581 (line in Coconut source)
                        if not _coconut_match_kwargs:  #581 (line in Coconut source)
                            _coconut_match_check_7 = True  #581 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #581 (line in Coconut source)
                        _coconut_match_check_7 = None  #581 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_60, Just, 'Just', 1, ())  #581 (line in Coconut source)
            if _coconut_match_check_7:  #581 (line in Coconut source)
                text = _coconut_match_set_name_text  #581 (line in Coconut source)

                return _coconut_tail_call_of(Ok)(text.decode("utf-8", "replace"))  #581 (line in Coconut source)



        if not _coconut_match_check_7:  #573 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _anything', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_3)  #573 (line in Coconut source)




def _finite(x: T.Any) -> T.Any:  #584 (line in Coconut source)
    return x.time if (isinstance)(x, Finite) else x  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finite)  #584 (line in Coconut source)


__all__ = [  #587 (line in Coconut source)
    "Conversion",  #588 (line in Coconut source)
    "Field",  #589 (line in Coconut source)
    "FieldParser",  #590 (line in Coconut source)
    "ResultError",  #591 (line in Coconut source)
    "Incompatible",  #592 (line in Coconut source)
    "UnexpectedNull",  #593 (line in Coconut source)
    "ConversionFailed",  #594 (line in Coconut source)
    "typeOid",  #595 (line in Coconut source)
    "typeInfo",  #596 (line in Coconut source)
    "typeInfoByOid",  #597 (line in Coconut source)
    "typename",  #598 (line in Coconut source)
    "name",  #599 (line in Coconut source)
    "tableOid",  #600 (line in Coconut source)
    "tableColumn",  #601 (line in Coconut source)
    "format_",  #602 (line in Coconut source)
    "returnError",  #603 (line in Coconut source)
    "fromField",  #604 (line in Coconut source)
    "optionalField",  #605 (line in Coconut source)
    "pgArrayFieldParser",  #606 (line in Coconut source)
    "fromFieldJSONByteString",  #607 (line in Coconut source)
    "fromJSONField"]  #608 (line in Coconut source)
