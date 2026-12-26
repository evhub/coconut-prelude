#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f57a360

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/SQLite/Simple/FromRow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.SQLite.Simple.FromRow: values of a type from rows. A data type or a
tuple has a column for each of its fields, and any fields that are rows
themselves have several. For a type of your own that's different, give it a
__fromRow__ method:

    data User(name: str, age: int):
        @staticmethod
        def __fromRow__() -> RowParser[User] = liftA2(User, field(str), field(int))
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import asTypeOf  #14 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.rows import ColumnOutOfBounds  #15 (line in Coconut source)
from prelude.base.rows import Dialect  #15 (line in Coconut source)
from prelude.base.rows import RowParser  #15 (line in Coconut source)
from prelude.base.rows import convert_row  #15 (line in Coconut source)
from prelude.base.rows import numFieldsRemaining  #15 (line in Coconut source)
from prelude.base.rows import row_parser  #15 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import ConversionFailed  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import Field  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import FieldParser  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import _field_parser  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import fromField  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Errors  #21 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #21 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import Null  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _type_name_of  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.ToField import toField  #23 (line in Coconut source)
from prelude.Data.Time import Day  #24 (line in Coconut source)
from prelude.Data.Time import UTCTime  #24 (line in Coconut source)
from prelude.typevars import TypeForm  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'T.Tuple[SQLData, ...]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'T.Tuple[SQLData, ...]', _coconut.globals())  #28 (line in Coconut source)



def _shortened(text: str) -> str:  #31 (line in Coconut source)
    return text if len(text) <= 20 else text[:15] + "[...]"  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortened)  #31 (line in Coconut source)


class _SQLite(Dialect):  #34 (line in Coconut source)
    to_field = "__toSQLData__"  #35 (line in Coconut source)
    scalars = (UTCTime, Day, SQLData, Null)  #36 (line in Coconut source)

    @_coconut_tco  #38 (line in Coconut source)
    def column(self, origin: T.Any, args: T.Tuple[T.Any, ...]) -> RowParser[T.Any]:  #38 (line in Coconut source)
        return _coconut_tail_call_of(fieldWith)(_field_parser(origin, args))  #39 (line in Coconut source)


    def is_null(self, column: T.Any) -> bool:  #41 (line in Coconut source)
        return (isinstance)(column, SQLNull)  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def to_column(self, x: T.Any) -> SQLData:  #43 (line in Coconut source)
        return _coconut_tail_call_of(toField)(x)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def unknown_error(self) -> ConversionFailed:  #45 (line in Coconut source)
        return _coconut_tail_call_of(ConversionFailed)(  #45 (line in Coconut source)
            "", "", "unknown error")  #46 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def mismatch(self, row: Row, slots: int) -> ConversionFailed:  #49 (line in Coconut source)
        return _coconut_tail_call_of(ConversionFailed)(  #50 (line in Coconut source)
            f"{len(row)} values: {[(_type_name_of(x), _shortened(repr(x))) for x in row]}",  #51 (line in Coconut source)
            f"at least {slots} slots in target type",  #52 (line in Coconut source)
            "mismatch between number of columns to convert and number in target type")  #53 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #50 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

_sqlite = _SQLite()  #57 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def fieldWith(parser: FieldParser[_coconut_typevar_A_0]) -> RowParser[_coconut_typevar_A_0]:  #60 (line in Coconut source)
    """
    fieldWith :: FieldParser a -> RowParser a
    -- the next column, converted with parser
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(RowParser)(lambda row, i:  #65 (line in Coconut source)
        ((fmap)(lambda x: (x, i + 1), asTypeOf(parser(Field(row[i], i)), Ok(())))  #66 (line in Coconut source)
        if i < len(row)  #67 (line in Coconut source)
        else Errors([ColumnOutOfBounds(i + 1),])))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldWith)  #60 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def field(tp: TypeForm[_coconut_typevar_A_1]) -> RowParser[_coconut_typevar_A_1]:  #72 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #72 (line in Coconut source)

        return fieldWith(fromField(tp))  #78 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('0 tp')  #72 (line in Coconut source)
    def field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #78 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #78 (line in Coconut source)

                return _coconut_tail_call_of(fieldWith)(fromField(tp))  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def field[A]', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




if TYPE_CHECKING:  #81 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def fromRow(tp: TypeForm[_coconut_typevar_A_2]) -> RowParser[_coconut_typevar_A_2]:  #81 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #81 (line in Coconut source)

        return row_parser(_sqlite, tp)  #90 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 tp')  #81 (line in Coconut source)
    def fromRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #90 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #90 (line in Coconut source)

                return _coconut_tail_call_of(row_parser)(_sqlite, tp)  #90 (line in Coconut source)



        if _coconut_match_check_1 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromRow[A]', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




_convert = _coconut_partial(convert_row, _sqlite)  #93 (line in Coconut source)


__all__ = [  #96 (line in Coconut source)
    "ColumnOutOfBounds",  #97 (line in Coconut source)
    "RowParser",  #98 (line in Coconut source)
    "fieldWith",  #99 (line in Coconut source)
    "field",  #100 (line in Coconut source)
    "numFieldsRemaining",  #101 (line in Coconut source)
    "fromRow"]  #102 (line in Coconut source)
