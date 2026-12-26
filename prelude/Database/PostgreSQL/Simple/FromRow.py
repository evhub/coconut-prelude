#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x175c8e58

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/FromRow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.FromRow: values of a type from rows. A data type or
a tuple has a column for each of its fields, and any fields that are rows
themselves have several, but a list or a Vector is one, with an array. For a
type of your own that's different, give it a __fromPGRow__ method:

    data User(name: str, age: int):
        @staticmethod
        def __fromPGRow__() -> RowParser[User] = liftA2(User, field(str), field(int))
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
from prelude.base.ok import Errors  #15 (line in Coconut source)
from prelude.base.ok import Ok  #15 (line in Coconut source)
from prelude.base.rows import ColumnOutOfBounds  #16 (line in Coconut source)
from prelude.base.rows import RowParser  #16 (line in Coconut source)
from prelude.base.rows import convert_row  #16 (line in Coconut source)
from prelude.base.rows import numFieldsRemaining  #16 (line in Coconut source)
from prelude.base.rows import row_parser  #16 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Oid  #20 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Types import Result  #20 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import ConversionFailed  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import Field  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import FieldParser  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import _field_parser  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import fromField  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import typename  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Connection  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Row  #24 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.ToField import _Parameters  #25 (line in Coconut source)
from prelude.typevars import TypeForm  #26 (line in Coconut source)


def _ellipsis(text: bytes) -> bytes:  #29 (line in Coconut source)
    return text if len(text) <= 15 else text[:10] + b"[...]"  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ellipsis)  #29 (line in Coconut source)


class _PostgreSQL(_Parameters):  #32 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def column(self, origin: T.Any, args: T.Tuple[T.Any, ...]) -> RowParser[T.Any]:  #33 (line in Coconut source)
        return _coconut_tail_call_of(fieldWith)(_field_parser(origin, args))  #34 (line in Coconut source)


    def is_null(  #36 (line in Coconut source)
        self,  #37 (line in Coconut source)
        column: (_coconut.typing.Tuple[Field, Maybe[bytes]])  #38 (line in Coconut source)
        ) -> bool:  #39 (line in Coconut source)
        return (isinstance)(column[1], Nothing)  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def unknown_error(self) -> ConversionFailed:  #41 (line in Coconut source)
        return _coconut_tail_call_of(ConversionFailed)(  #41 (line in Coconut source)
            errMessage="unknown error")  #42 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def mismatch(self, row: Row, slots: int) -> ConversionFailed:  #45 (line in Coconut source)
        return _coconut_tail_call_of(ConversionFailed)(  #46 (line in Coconut source)
            f"{len(row)} values: {[(typename(f), (fmap)(_ellipsis, value)) for f, value in row]}",  #47 (line in Coconut source)
            nothing,  #48 (line in Coconut source)
            "",  #49 (line in Coconut source)
            f"{'at least ' if slots > len(row) else ''}{slots} slots in target type",  #50 (line in Coconut source)
            "mismatch between number of columns to convert and number in target type")  #51 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #46 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #46 (line in Coconut source)

_postgres = _PostgreSQL()  #55 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def fieldWith(parser: FieldParser[_coconut_typevar_A_0]) -> RowParser[_coconut_typevar_A_0]:  #58 (line in Coconut source)
    """
    fieldWith :: FieldParser a -> RowParser a
    -- the next column, converted with parser
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(RowParser)(lambda row, i:  #63 (line in Coconut source)
        ((fmap)(lambda x: (x, i + 1), asTypeOf(parser(*row[i]), Ok(())))  #64 (line in Coconut source)
        if i < len(row)  #65 (line in Coconut source)
        else Errors([ColumnOutOfBounds(i + 1),])))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldWith)  #58 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def field(tp: TypeForm[_coconut_typevar_A_1]) -> RowParser[_coconut_typevar_A_1]:  #70 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #70 (line in Coconut source)

        return fieldWith(fromField(tp))  #76 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 tp')  #70 (line in Coconut source)
    def field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #76 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #76 (line in Coconut source)

                return _coconut_tail_call_of(fieldWith)(fromField(tp))  #76 (line in Coconut source)



        if _coconut_match_check_0 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def field[A]', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




if TYPE_CHECKING:  #79 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def fromRow(tp: TypeForm[_coconut_typevar_A_2]) -> RowParser[_coconut_typevar_A_2]:  #79 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromPGRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  list or a Vector is a row of any length (an array is in Only[type int[]],
    --  or field(type int[])), a Maybe of a row is Nothing if all of its columns are
    --  NULL (as in a LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #79 (line in Coconut source)

        return row_parser(_postgres, tp)  #89 (line in Coconut source)


else:  #79 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    @_coconut_match_params('0 tp')  #79 (line in Coconut source)
    def fromRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromPGRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  list or a Vector is a row of any length (an array is in Only[type int[]],
    --  or field(type int[])), a Maybe of a row is Nothing if all of its columns are
    --  NULL (as in a LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #79 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not _coconut_match_check_1:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #89 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #89 (line in Coconut source)

                return _coconut_tail_call_of(row_parser)(_postgres, tp)  #89 (line in Coconut source)



        if _coconut_match_check_1 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromRow[A]', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




def _converted_rows(  #92 (line in Coconut source)
    parser: RowParser[T.Any],  #93 (line in Coconut source)
    conn: Connection,  #94 (line in Coconut source)
    result: Result  #95 (line in Coconut source)
    ) -> T.List[T.Any]:  #96 (line in Coconut source)
    """Each row of a result."""  #97 (line in Coconut source)
    _coconut_where_fields_0 = [  #105 (line in Coconut source)
        Field(result, i, Oid(column.typeOid), conn)  #106 (line in Coconut source)
        for i, column in enumerate(result.columns)]  #107 (line in Coconut source)


    return [  #98 (line in Coconut source)
        convert_row(_postgres, parser, [  #99 (line in Coconut source)
            (f, nothing if value is None else Just(value))  #100 (line in Coconut source)
            for f, value in zip(_coconut_where_fields_0, row)])  #101 (line in Coconut source)
        for row in result.rows]  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted_rows)  #92 (line in Coconut source)


__all__ = [  #111 (line in Coconut source)
    "ColumnOutOfBounds",  #112 (line in Coconut source)
    "RowParser",  #113 (line in Coconut source)
    "fieldWith",  #114 (line in Coconut source)
    "field",  #115 (line in Coconut source)
    "numFieldsRemaining",  #116 (line in Coconut source)
    "fromRow"]  #117 (line in Coconut source)
