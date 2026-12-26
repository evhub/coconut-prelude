#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcdebd960

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/SQLite/Simple/FromField.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.SQLite.Simple.FromField: values of a type from the columns of a row.
Types are given as they are to Data.Aeson's decode: int, Maybe[int], int?,
Day, a newtype, or an alias of one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.newtype import Wrapper  #11 (line in Coconut source)
from prelude.base.rows import _is_enumeration  #12 (line in Coconut source)
from prelude.base.rows import _is_subclass  #12 (line in Coconut source)
from prelude.base.rows import _name_of  #12 (line in Coconut source)
from prelude.base.rows import _variants  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Time import Day  #14 (line in Coconut source)
from prelude.Data.Time import UTCTime  #14 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Errors  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Result  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseDay  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseUTCTime  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Null  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLBlob  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLFloat  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLInteger  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLText  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _type_name_of  #17 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import fromSQLData  #17 (line in Coconut source)
from prelude.util import field_types  #28 (line in Coconut source)
from prelude.util import type_parts  #28 (line in Coconut source)


class Field(_coconut.NamedTuple("Field", [("result", 'SQLData'), ("column", 'int')])):  #31 (line in Coconut source)
    """
    data Field = Field { result :: SQLData, column :: Int }
    -- a value from the database, and which column it's from
    """  #35 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('result', 'column')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        result: SQLData  #31 (line in Coconut source)
        column: int  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, column,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'column'))  #31 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    FieldParser = _coconut.TypeAliasType("FieldParser", '_coconut.typing.Callable[[Field], Result[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    FieldParser = _coconut_type_alias('FieldParser', '_coconut.typing.Callable[[Field], Result[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #38 (line in Coconut source)



class ResultError(Exception):  #41 (line in Coconut source)
    """
    data ResultError = Incompatible {..} | UnexpectedNull {..} | ConversionFailed {..}
    -- why a value isn't of the type that it should be
    """  #45 (line in Coconut source)

    def __init__(  #47 (line in Coconut source)
        self,  #48 (line in Coconut source)
        errSQLType: str="",  #49 (line in Coconut source)
        errHaskellType: str="",  #50 (line in Coconut source)
        errMessage: str=""):  #51 (line in Coconut source)
        super().__init__(errSQLType, errHaskellType, errMessage)  #53 (line in Coconut source)
        self.errSQLType = errSQLType  # NOQA (an exception's fields)  #54 (line in Coconut source)
        self.errHaskellType = errHaskellType  # NOQA (an exception's fields)  #55 (line in Coconut source)
        self.errMessage = errMessage  # NOQA (an exception's fields)  #56 (line in Coconut source)


    def __str__(self) -> str:  #58 (line in Coconut source)
        return (f"{self.errSQLType} as {self.errHaskellType}: {self.errMessage}")  #59 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #58 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #58 (line in Coconut source)

class Incompatible(ResultError):  #63 (line in Coconut source)
    """The types of the column and the value aren't compatible."""  #64 (line in Coconut source)


class UnexpectedNull(ResultError):  #67 (line in Coconut source)
    """NULL, for a type that has no such value."""  #68 (line in Coconut source)


class ConversionFailed(ResultError):  #71 (line in Coconut source)
    """The value isn't one that can be converted."""  #72 (line in Coconut source)


def fieldData(field: Field) -> SQLData:  #75 (line in Coconut source)
    """
    fieldData :: Field -> SQLData
    """  #78 (line in Coconut source)
    return field.result  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldData)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def returnError(  #82 (line in Coconut source)
    make: _coconut.typing.Callable[[str, str, str], Exception],  #83 (line in Coconut source)
    field: Field,  #84 (line in Coconut source)
    msg: str,  #85 (line in Coconut source)
    tp: T.Any=T.Any  #86 (line in Coconut source)
    ) -> Result[T.Any]:  #87 (line in Coconut source)
    """
    returnError :: (Typeable a, Exception err) => (String -> String -> String -> err) -> Field -> String -> Ok a
    -- e.g. returnError(ConversionFailed, field, "not a color", Color)
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(Errors)([make(_type_name_of(field.result), _name_of(tp), msg),])  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returnError)  #82 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def fromField(tp: T.Any) -> FieldParser[T.Any]:  #95 (line in Coconut source)
    """
    fromField :: FromField a => FieldParser a
    -- overridden by a static __fromField__(field, *args) method, where args
    --  are the type's arguments
    """  #100 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #102 (line in Coconut source)


    return _coconut_tail_call_of(_field_parser)(_coconut_where_origin_0, _coconut_where_args_0)  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromField)  #95 (line in Coconut source)


def _checked(tp: T.Any, sql_type: T.Any, expected: str) -> FieldParser[T.Any]:  #105 (line in Coconut source)
    """A parser of a tp from a column that has to be of an sql_type."""  #106 (line in Coconut source)
    return lambda f: (  #107 (line in Coconut source)
        Ok(tp(fromSQLData(f.result))) if (isinstance)(f.result, sql_type)  #108 (line in Coconut source)
        else returnError(ConversionFailed, f, expected, tp))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #105 (line in Coconut source)


def _from_text(tp: T.Any, read: _coconut.typing.Callable[[str], Either[str, T.Any]]) -> FieldParser[T.Any]:  #113 (line in Coconut source)
    return lambda f: (  #114 (line in Coconut source)
        either(  #115 (line in Coconut source)
            lambda msg: returnError(ConversionFailed, f, msg, tp),  #116 (line in Coconut source)
            Ok,  #117 (line in Coconut source)
            read(fromSQLData(f.result))) if  #118 (line in Coconut source)
        (isinstance)(f.result, SQLText) else returnError(  #120 (line in Coconut source)
            ConversionFailed, f, "expecting SQLText column type", tp))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_text)  #113 (line in Coconut source)


def _nullable(  #126 (line in Coconut source)
    parser: FieldParser[T.Any],  #127 (line in Coconut source)
    null: T.Any,  #128 (line in Coconut source)
    just: _coconut.typing.Callable[[T.Any], T.Any]=ident  #129 (line in Coconut source)
    ) -> FieldParser[T.Any]:  #130 (line in Coconut source)
    return lambda f: Ok(null) if (isinstance)(f.result, SQLNull) else (fmap)(just, parser(f))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nullable)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _bool(f: Field) -> Result[T.Any]:  #134 (line in Coconut source)
    _coconut_where_value_0 = fromSQLData(f.result)  #141 (line in Coconut source)


    if (isinstance)(f.result, SQLInteger) and _coconut_where_value_0 in (0, 1):  #136 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(_coconut_where_value_0 == 1)  #136 (line in Coconut source)
    return _coconut_tail_call_of(returnError)(  #137 (line in Coconut source)
            ConversionFailed, f, f"bool must be 0 or 1, got {_coconut_where_value_0!r}", bool)  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool)  #134 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _null(f: Field) -> Result[T.Any]:  #144 (line in Coconut source)
    if (isinstance)(f.result, SQLNull):  #147 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(Null())  #146 (line in Coconut source)
    return _coconut_tail_call_of(returnError)(ConversionFailed, f, "data is not null", Null)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null)  #144 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _field_parser(origin: T.Any, args: T.Tuple[T.Any, ...]) -> FieldParser[T.Any]:  #152 (line in Coconut source)

        _coconut_case_origin_0 = origin  #154 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromField__"):  #156 (line in Coconut source)
            return lambda f: method(_coconut_case_origin_0, "__fromField__")(f, *args)  #157 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #158 (line in Coconut source)
        if _coconut_case_origin_1 in (T.Any, object):  #158 (line in Coconut source)
            return lambda f: Ok(fromSQLData(f.result))  #158 (line in Coconut source)
        _coconut_case_item_0 = origin  #159 (line in Coconut source)
        if _coconut.bool():  #159 (line in Coconut source)
            return lambda f: Ok(f.result)  #159 (line in Coconut source)
        _coconut_case_item_1 = origin  #160 (line in Coconut source)
        if _coconut.bool():  #160 (line in Coconut source)
            return _null  #160 (line in Coconut source)
        _coconut_case_item_2 = origin  #161 (line in Coconut source)
        if _coconut.bool():  #161 (line in Coconut source)
            return _bool  #161 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #162 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_2, int):  #162 (line in Coconut source)
            return _checked(  #162 (line in Coconut source)
                _coconut_case_origin_2, SQLInteger, "need an int")  #163 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #165 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_3, float):  #165 (line in Coconut source)
            return (_checked(_coconut_case_origin_3, (SQLFloat, SQLInteger), "expecting an SQLFloat column type"))  #166 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #168 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_4, str):  #168 (line in Coconut source)
            return _checked(  #168 (line in Coconut source)
                _coconut_case_origin_4, SQLText, "need a text")  #169 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #171 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, bytes):  #171 (line in Coconut source)
            return _checked(  #171 (line in Coconut source)
                _coconut_case_origin_5, SQLBlob, "expecting SQLBlob column type")  #172 (line in Coconut source)
        _coconut_case_item_3 = origin  #174 (line in Coconut source)
        if _coconut.bool():  #174 (line in Coconut source)
            return _from_text(UTCTime, parseUTCTime)  #174 (line in Coconut source)
        _coconut_case_item_4 = origin  #175 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            return _from_text(Day, parseDay)  #175 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #176 (line in Coconut source)
        if _coconut_case_origin_6 is Maybe or _coconut_case_origin_6 is Just:  #176 (line in Coconut source)
            return (_nullable(fromField(args[0] if args else T.Any), nothing, Just))  #177 (line in Coconut source)
        _coconut_case_item_5 = origin  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            if type(None) in args:  #179 (line in Coconut source)
                return (_nullable(_first_that_fits([tp for tp in args if tp is not type(None)]), None))  #180 (line in Coconut source)
        if _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #182 (line in Coconut source)
            return _first_that_fits(list(_coconut_case_args_0))  #182 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_1 = _coconut_sentinel  #183 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_7, Wrapper):  #183 (line in Coconut source)
            inner = fromField(*field_types(_coconut_case_origin_7, _coconut_case_args_1).values())  #184 (line in Coconut source)
            return lambda f: (fmap)(_coconut_case_origin_7, inner(f))  #185 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_sentinel  #186 (line in Coconut source)
        if _is_enumeration(_coconut_case_origin_8):  #186 (line in Coconut source)
            return _enumeration(_coconut_case_origin_8)  #186 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #187 (line in Coconut source)
        raise TypeError(f"no FromField instance for {_name_of(_coconut_case_origin_9)}")  #188 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'FieldParser[T.Any]'})  #152 (line in Coconut source)
    def _field_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #154 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #154 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_0  #154 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #154 (line in Coconut source)
                args = _coconut_match_set_name_args  #154 (line in Coconut source)
                if (defines)(origin, "__fromField__"):  #156 (line in Coconut source)

                    return lambda f: method(origin, "__fromField__")(f, *args)  #157 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_0 = False  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #158 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #158 (line in Coconut source)
                if origin in (T.Any, object):  #158 (line in Coconut source)

                    return lambda f: Ok(fromSQLData(f.result))  #158 (line in Coconut source)
                else:  #158 (line in Coconut source)
                    _coconut_match_check_0 = False  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                if _coconut_match_args[0] == SQLData:  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)

                return lambda f: Ok(f.result)  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2:  #160 (line in Coconut source)
                if _coconut_match_args[0] == Null:  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)

                return _null  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2:  #161 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)

                return _bool  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #162 (line in Coconut source)
                if (_is_subclass)(origin, int):  #162 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(  #162 (line in Coconut source)
                        origin, SQLInteger, "need an int")  #163 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_0 = False  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #165 (line in Coconut source)
                if (_is_subclass)(origin, float):  #165 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(origin, (SQLFloat, SQLInteger), "expecting an SQLFloat column type")  #166 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut_match_check_0 = False  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #168 (line in Coconut source)
                if (_is_subclass)(origin, str):  #168 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(  #168 (line in Coconut source)
                        origin, SQLText, "need a text")  #169 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_0 = False  #168 (line in Coconut source)

        if not _coconut_match_check_0:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #171 (line in Coconut source)
                if (_is_subclass)(origin, bytes):  #171 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(  #171 (line in Coconut source)
                        origin, SQLBlob, "expecting SQLBlob column type")  #172 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_0 = False  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)

                return _coconut_tail_call_of(_from_text)(UTCTime, parseUTCTime)  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2:  #175 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #175 (line in Coconut source)
                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                        _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)

                return _coconut_tail_call_of(_from_text)(Day, parseDay)  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #176 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #176 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #176 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #176 (line in Coconut source)
                args = _coconut_match_set_name_args  #176 (line in Coconut source)
                if origin is Maybe or origin is Just:  #176 (line in Coconut source)

                    return _coconut_tail_call_of(_nullable)(fromField(args[0] if args else T.Any), nothing, Just)  #177 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    _coconut_match_check_0 = False  #176 (line in Coconut source)

        if not _coconut_match_check_0:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #179 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #179 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_4  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                args = _coconut_match_set_name_args  #179 (line in Coconut source)
                if type(None) in args:  #179 (line in Coconut source)

                    return _coconut_tail_call_of(_nullable)(_first_that_fits([tp for tp in args if tp is not type(None)]), None)  #180 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_0 = False  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #182 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #182 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_5  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                args = _coconut_match_set_name_args  #182 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)(list(args))  #182 (line in Coconut source)

        if not _coconut_match_check_0:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #183 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #183 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_6  #183 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_7  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_match_check_0:  #183 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #183 (line in Coconut source)
                args = _coconut_match_set_name_args  #183 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #183 (line in Coconut source)

                    inner = fromField(*field_types(origin, args).values())  #184 (line in Coconut source)
                    return lambda f: (fmap)(origin, inner(f))  #185 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_0 = False  #183 (line in Coconut source)

        if not _coconut_match_check_0:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #186 (line in Coconut source)
                if _is_enumeration(origin):  #186 (line in Coconut source)

                    return _coconut_tail_call_of(_enumeration)(origin)  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_0 = False  #186 (line in Coconut source)

        if not _coconut_match_check_0:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_match_check_0:  #187 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #187 (line in Coconut source)

                raise TypeError(f"no FromField instance for {_name_of(origin)}")  #188 (line in Coconut source)



        if _coconut_match_check_0 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field_parser', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)




def _first_that_fits(tps: T.List[T.Any]) -> FieldParser[T.Any]:  #191 (line in Coconut source)
    _coconut_where_parsers_0 = (  #193 (line in Coconut source)
        (tuple)(  #196 (line in Coconut source)
        (map)(fromField, tps)))  #195 (line in Coconut source)


    return lambda f: reduce(alt, (parser(f) for parser in _coconut_where_parsers_0))  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #191 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _enumeration(origin: T.Any) -> FieldParser[T.Any]:  #200 (line in Coconut source)
    _coconut_where_names_0 = {tp.__name__: tp for tp in _variants(origin)}  #207 (line in Coconut source)


    return _coconut_tail_call_of(_from_text)(  #201 (line in Coconut source)
        origin,  #202 (line in Coconut source)
        lambda name: Right(_coconut_where_names_0[name]()) if name in _coconut_where_names_0 else Left(  #203 (line in Coconut source)
            f"not a {origin.__name__}: {name}"))  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enumeration)  #200 (line in Coconut source)


__all__ = [  #210 (line in Coconut source)
    "FieldParser",  #211 (line in Coconut source)
    "Field",  #212 (line in Coconut source)
    "ResultError",  #213 (line in Coconut source)
    "Incompatible",  #214 (line in Coconut source)
    "UnexpectedNull",  #215 (line in Coconut source)
    "ConversionFailed",  #216 (line in Coconut source)
    "fieldData",  #217 (line in Coconut source)
    "returnError",  #218 (line in Coconut source)
    "fromField"]  #219 (line in Coconut source)
