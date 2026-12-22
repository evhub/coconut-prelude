#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1bea8fe1

# Compiled with Coconut version 3.4.0-post_dev17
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.newtype import Wrapper  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Time import Day  #13 (line in Coconut source)
from prelude.Data.Time import UTCTime  #13 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Errors  #14 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #14 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Result  #14 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseDay  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple.Time import parseUTCTime  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Null  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLBlob  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLFloat  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLInteger  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLText  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _type_name_of  #16 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import fromSQLData  #16 (line in Coconut source)
from prelude.util import _union_variants  #19 (line in Coconut source)
from prelude.util import field_types  #19 (line in Coconut source)
from prelude.util import type_parts  #19 (line in Coconut source)


class Field(_coconut.typing.NamedTuple("Field", [("result", 'SQLData'), ("column", 'int')])):  #22 (line in Coconut source)
    """
    data Field = Field { result :: SQLData, column :: Int }
    -- a value from the database, and which column it's from
    """  #26 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('result', 'column')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        result: SQLData  #22 (line in Coconut source)
        column: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, column,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'column'))  #22 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    FieldParser: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Field], Result[_coconut_typevar_A_0]]'  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    FieldParser = _coconut_type_alias('FieldParser', '_coconut.typing.Callable[[Field], Result[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #29 (line in Coconut source)



class ResultError(Exception):  #32 (line in Coconut source)
    """
    data ResultError = Incompatible {..} | UnexpectedNull {..} | ConversionFailed {..}
    -- why a value isn't of the type that it should be
    """  #36 (line in Coconut source)

    def __init__(self, errSQLType: str="", errHaskellType: str="", errMessage: str=""):  #38 (line in Coconut source)
        super().__init__(errSQLType, errHaskellType, errMessage)  #39 (line in Coconut source)
        self.errSQLType = errSQLType  # NOQA (an exception's fields)  #40 (line in Coconut source)
        self.errHaskellType = errHaskellType  # NOQA (an exception's fields)  #41 (line in Coconut source)
        self.errMessage = errMessage  # NOQA (an exception's fields)  #42 (line in Coconut source)


    def __str__(self) -> str:  #44 (line in Coconut source)
        return "{_coconut_format_0} as {_coconut_format_1}: {_coconut_format_2}".format(_coconut_format_0=(self.errSQLType), _coconut_format_1=(self.errHaskellType), _coconut_format_2=(self.errMessage))  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

class Incompatible(ResultError):  #47 (line in Coconut source)
    """The types of the column and the value aren't compatible."""  #48 (line in Coconut source)


class UnexpectedNull(ResultError):  #51 (line in Coconut source)
    """NULL, for a type that has no such value."""  #52 (line in Coconut source)


class ConversionFailed(ResultError):  #55 (line in Coconut source)
    """The value isn't one that can be converted."""  #56 (line in Coconut source)


def fieldData(field: Field) -> SQLData:  #59 (line in Coconut source)
    """
    fieldData :: Field -> SQLData
    """  #62 (line in Coconut source)
    return field.result  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldData)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def returnError(make: _coconut.typing.Callable[[str, str, str], Exception], field: Field, msg: str, tp: T.Any=T.Any) -> Result[T.Any]:  #66 (line in Coconut source)
    """
    returnError :: (Typeable a, Exception err) => (String -> String -> String -> err) -> Field -> String -> Ok a
    -- e.g. returnError(ConversionFailed, field, "not a color", Color)
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(Errors)([make(_type_name_of(field.result), _name_of(tp), msg),])  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(returnError)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def fromField(tp: T.Any) -> FieldParser[T.Any]:  #74 (line in Coconut source)
    """
    fromField :: FromField a => FieldParser a
    -- overridden by a static __fromField__(field, *args) method, where args
    --  are the type's arguments
    """  #79 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #81 (line in Coconut source)


    return _coconut_tail_call_of(_field_parser)(_coconut_where_origin_0, _coconut_where_args_0)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromField)  #74 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _name_of(tp: T.Any) -> str:  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #84 (line in Coconut source)
        if _coconut_tail_operand_0:  #84 (line in Coconut source)
            return _coconut_tail_operand_0  #84 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #84 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_of)  #84 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: T.Any) -> bool:  #87 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #87 (line in Coconut source)


def _variants(origin: T.Any) -> T.List[T.Any]:  #90 (line in Coconut source)
    return list(_union_variants(origin)) or ([origin,] if (hasattr)(origin, "_fields") else [])  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #90 (line in Coconut source)


def _is_enumeration(origin: T.Any) -> bool:  #94 (line in Coconut source)
    return (isinstance)(origin, type) and bool(_variants(origin)) and all((tp._fields == () for tp in _variants(origin)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #94 (line in Coconut source)


def _checked(tp: T.Any, sql_type: T.Any, expected: str) -> FieldParser[T.Any]:  #98 (line in Coconut source)
    """A parser of a tp from a column that has to be of an sql_type."""  #99 (line in Coconut source)
    return lambda f: (  #100 (line in Coconut source)
        Ok(tp(fromSQLData(f.result))) if (isinstance)(f.result, sql_type)  #101 (line in Coconut source)
        else returnError(ConversionFailed, f, expected, tp))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #98 (line in Coconut source)


def _from_text(tp: T.Any, read: _coconut.typing.Callable[[str], Either[str, T.Any]]) -> FieldParser[T.Any]:  #106 (line in Coconut source)
    return lambda f: (  #107 (line in Coconut source)
        either(lambda msg: returnError(ConversionFailed, f, msg, tp), Ok, read(fromSQLData(f.result)))  #108 (line in Coconut source)
        if (isinstance)(f.result, SQLText) else returnError(ConversionFailed, f, "expecting SQLText column type", tp))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_text)  #106 (line in Coconut source)


def _nullable(parser: FieldParser[T.Any], null: T.Any, just: _coconut.typing.Callable[[T.Any], T.Any]=ident) -> FieldParser[T.Any]:  #113 (line in Coconut source)
    return lambda f: Ok(null) if (isinstance)(f.result, SQLNull) else (fmap)(just, parser(f))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nullable)  #113 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _bool(f: Field) -> Result[T.Any]:  #117 (line in Coconut source)
    _coconut_where_value_0 = fromSQLData(f.result)  #122 (line in Coconut source)


    if (isinstance)(f.result, SQLInteger) and _coconut_where_value_0 in (0, 1):  #119 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(_coconut_where_value_0 == 1)  #119 (line in Coconut source)
    return _coconut_tail_call_of(returnError)(ConversionFailed, f, "bool must be 0 or 1, got {_coconut_format_0!r}".format(_coconut_format_0=(_coconut_where_value_0)), bool)  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bool)  #117 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _null(f: Field) -> Result[T.Any]:  #125 (line in Coconut source)
    if (isinstance)(f.result, SQLNull):  #126 (line in Coconut source)
        return _coconut_tail_call_of(Ok)(Null())  #126 (line in Coconut source)
    return _coconut_tail_call_of(returnError)(ConversionFailed, f, "data is not null", Null)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null)  #125 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _field_parser(origin: T.Any, args: T.Tuple[T.Any, ...]) -> FieldParser[T.Any]:  #129 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'FieldParser[T.Any]'})  #130 (line in Coconut source)
    def _field_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #129 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #131 (line in Coconut source)
                origin = _coconut_sentinel  #131 (line in Coconut source)
                args = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #131 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #131 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_0  #131 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #131 (line in Coconut source)
                args = _coconut_match_set_name_args  #131 (line in Coconut source)
                if (defines)(origin, "__fromField__"):  #131 (line in Coconut source)

                    return lambda f: method(origin, "__fromField__")(f, *args)  #131 (line in Coconut source)
                else:  #131 (line in Coconut source)
                    _coconut_match_check_0 = False  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #132 (line in Coconut source)
                origin = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #132 (line in Coconut source)
                if origin in (T.Any, object):  #132 (line in Coconut source)

                    return lambda f: Ok(fromSQLData(f.result))  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
            if _coconut_match_args_len == 2:  #133 (line in Coconut source)
                if _coconut_match_args[0] == SQLData:  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)

                return lambda f: Ok(f.result)  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
            if _coconut_match_args_len == 2:  #134 (line in Coconut source)
                if _coconut_match_args[0] == Null:  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)

                return _null  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
            if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)

                return _bool  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #136 (line in Coconut source)
                origin = _coconut_sentinel  #136 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #136 (line in Coconut source)
                if (_is_subclass)(origin, int):  #136 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(origin, SQLInteger, "need an int")  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_0 = False  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #137 (line in Coconut source)
                origin = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #137 (line in Coconut source)
                if (_is_subclass)(origin, float):  #137 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(origin, (SQLFloat, SQLInteger), "expecting an SQLFloat column type")  #138 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_0 = False  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #140 (line in Coconut source)
                origin = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #140 (line in Coconut source)
                if (_is_subclass)(origin, str):  #140 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(origin, SQLText, "need a text")  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_0 = False  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #141 (line in Coconut source)
                origin = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #141 (line in Coconut source)
                if (_is_subclass)(origin, bytes):  #141 (line in Coconut source)

                    return _coconut_tail_call_of(_checked)(origin, SQLBlob, "expecting SQLBlob column type")  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut_match_check_0 = False  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
            if _coconut_match_args_len == 2:  #142 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)

                return _coconut_tail_call_of(_from_text)(UTCTime, parseUTCTime)  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
            if _coconut_match_args_len == 2:  #143 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)

                return _coconut_tail_call_of(_from_text)(Day, parseDay)  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #144 (line in Coconut source)
                origin = _coconut_sentinel  #144 (line in Coconut source)
                args = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #144 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #144 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #144 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #144 (line in Coconut source)
                args = _coconut_match_set_name_args  #144 (line in Coconut source)
                if origin is Maybe or origin is Just:  #144 (line in Coconut source)

                    return _coconut_tail_call_of(_nullable)(fromField(args[0] if args else T.Any), nothing, Just)  #145 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut_match_check_0 = False  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #147 (line in Coconut source)
                args = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #147 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #147 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_4  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                args = _coconut_match_set_name_args  #147 (line in Coconut source)
                if type(None) in args:  #147 (line in Coconut source)

                    return _coconut_tail_call_of(_nullable)(_first_that_fits([tp for tp in args if tp is not type(None)]), None)  #148 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut_match_check_0 = False  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #150 (line in Coconut source)
                args = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #150 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #150 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_5  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                args = _coconut_match_set_name_args  #150 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)(list(args))  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #151 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #151 (line in Coconut source)
                origin = _coconut_sentinel  #151 (line in Coconut source)
                args = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #151 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #151 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_6  #151 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_7  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #151 (line in Coconut source)
                args = _coconut_match_set_name_args  #151 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #151 (line in Coconut source)

                    inner = fromField(*field_types(origin, args).values())  #152 (line in Coconut source)
                    return lambda f: (fmap)(origin, inner(f))  #153 (line in Coconut source)
                else:  #151 (line in Coconut source)
                    _coconut_match_check_0 = False  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #154 (line in Coconut source)
                origin = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #154 (line in Coconut source)
                if _is_enumeration(origin):  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_enumeration)(origin)  #154 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut_match_check_0 = False  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #155 (line in Coconut source)
                origin = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #155 (line in Coconut source)

                raise TypeError("no FromField instance for {_coconut_format_0}".format(_coconut_format_0=(_name_of(origin))))  #156 (line in Coconut source)



        if _coconut_match_check_0 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field_parser:', _coconut_match_args)  #129 (line in Coconut source)




def _first_that_fits(tps: T.List[T.Any]) -> FieldParser[T.Any]:  #159 (line in Coconut source)
    _coconut_where_parsers_0 = (  #161 (line in Coconut source)
        (tuple)(  #164 (line in Coconut source)
        (map)(fromField, tps)))  #163 (line in Coconut source)


    return lambda f: reduce(alt, (parser(f) for parser in _coconut_where_parsers_0))  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #159 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _enumeration(origin: T.Any) -> FieldParser[T.Any]:  #168 (line in Coconut source)
    _coconut_where_names_0 = {tp.__name__: tp for tp in _variants(origin)}  #170 (line in Coconut source)


    return _coconut_tail_call_of(_from_text)(origin, lambda name: Right(_coconut_where_names_0[name]()) if name in _coconut_where_names_0 else Left("not a {_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(origin.__name__), _coconut_format_1=(name))))  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enumeration)  #168 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "FieldParser",  #174 (line in Coconut source)
    "Field",  #175 (line in Coconut source)
    "ResultError",  #176 (line in Coconut source)
    "Incompatible",  #177 (line in Coconut source)
    "UnexpectedNull",  #178 (line in Coconut source)
    "ConversionFailed",  #179 (line in Coconut source)
    "fieldData",  #180 (line in Coconut source)
    "returnError",  #181 (line in Coconut source)
    "fromField"]  #182 (line in Coconut source)
