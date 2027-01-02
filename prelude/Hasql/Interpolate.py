#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa3a11d14

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/Interpolate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Interpolate: SQL with values in it, which are sent as its parameters,
and results read as a type says (the hasql-interpolate package).

    data Person(name: str, age: Maybe[int])

    def older_than(age: int) -> Statement[Unit, Person[]] =
        interp(True, sql("select name, age from people where age > #{age}", age=age), type Person[])

#{…} is a value, and ^{…} another piece of SQL. Like the templates of
Text.Shakespeare, sql finds names in what it's given: names, or whole scopes,
such as locals().

A statement's type says how many rows there should be: (;) for none at all,
A? or Maybe[A] for one at most, A[] and T.Tuple[A, ...] for any number,
OneRow[A] for exactly one, and RowsAffected for how many were changed. A row
is a tuple, a data type, or what a single column has; its types are as in
Hasql.Implicits.Encoders, except that an int can come from any of the
integral types, and a float from both of the floating ones. Types of one's
own define the static methods __decodeValue__, __decodeRow__, or
__decodeResult__, which take the type's arguments, and __encodeValue__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import struct as _struct  #24 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

from prelude.base.deriving import deriving  #27 (line in Coconut source)
from prelude.base.deriving import Ord  #27 (line in Coconut source)
from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.base.types import Maybe  #29 (line in Coconut source)
from prelude.base.types import Right  #29 (line in Coconut source)
from prelude.base.types import Unit  #29 (line in Coconut source)
from prelude.base.types import error  #29 (line in Coconut source)
from prelude.Data.Aeson.Types import Value as _JSON  #30 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #31 (line in Coconut source)
from prelude.Data.Aeson import encode  #31 (line in Coconut source)
from prelude.Data.Int import Int16  #32 (line in Coconut source)
from prelude.Data.Int import Int32  #32 (line in Coconut source)
from prelude.Data.Int import Int64  #32 (line in Coconut source)
from prelude.Data.IP import AddrRange  #33 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #34 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #35 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #36 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #36 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #37 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #37 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #37 (line in Coconut source)
from prelude.Data.UUID import UUID  #38 (line in Coconut source)
import prelude.Hasql.Decoders as _D  #39 (line in Coconut source)
import prelude.Hasql.Encoders as _E  #40 (line in Coconut source)
from prelude.Hasql.DynamicStatements.Snippet import Snippet  #41 (line in Coconut source)
from prelude.Hasql.DynamicStatements.Snippet import encoderAndParam  #41 (line in Coconut source)
from prelude.Hasql.DynamicStatements.Snippet import encoder_of  #41 (line in Coconut source)
from prelude.Hasql.DynamicStatements.Snippet import param  #41 (line in Coconut source)
from prelude.Hasql.DynamicStatements.Snippet import sql as _piece  #41 (line in Coconut source)
from prelude.Hasql.DynamicStatements.Snippet import toSql  #41 (line in Coconut source)
from prelude.Hasql.Implicits.Encoders import _is_kind_of  #44 (line in Coconut source)
from prelude.Hasql.Implicits.Encoders import _is_list  #44 (line in Coconut source)
from prelude.Hasql.Implicits.Encoders import defaultParam  #44 (line in Coconut source)
from prelude.Hasql.Implicits.Encoders import valueEncoder  #44 (line in Coconut source)
from prelude.Hasql.Internal import NonNullable  #50 (line in Coconut source)
from prelude.Hasql.Internal import Nullable  #50 (line in Coconut source)
from prelude.Hasql.Internal import NullableOrNot  #50 (line in Coconut source)
from prelude.Hasql.Internal import TYPES  #50 (line in Coconut source)
from prelude.Hasql.Lexer import Token  #51 (line in Coconut source)
from prelude.Hasql.Lexer import tokens  #51 (line in Coconut source)
from prelude.Hasql.Statement import Statement  #52 (line in Coconut source)
from prelude.PostgreSQL.Binary import Decoding as _Binary  #53 (line in Coconut source)
from prelude.Text.Parsec import parse  #54 (line in Coconut source)
from prelude.Text.Shakespeare.Base import Scope  #55 (line in Coconut source)
from prelude.Text.Shakespeare.Base import derefValue  #55 (line in Coconut source)
from prelude.Text.Shakespeare.Base import make_scope  #55 (line in Coconut source)
from prelude.Text.Shakespeare.Base import parseDeref  #55 (line in Coconut source)
from prelude.typevars import TypeForm  #56 (line in Coconut source)
from prelude.util import field_types  #57 (line in Coconut source)
from prelude.util import type_parts  #57 (line in Coconut source)


# SQL:


#: a piece of SQL with its parameters, a Monoid
Sql = Snippet  #64 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def sql(text: str, /, *scopes: Scope, **names: T.Any) -> Sql:  #67 (line in Coconut source)
    """
    sql :: QuasiQuoter
    -- SQL with #{values} and ^{pieces of SQL}, whose names are those given.
    --  Comments are left out, and there's no more than one space anywhere
    --  outside of quotes
    """  #73 (line in Coconut source)
    _coconut_where_parts_0, _coconut_where_ends_with_space_0 = tokens(text)  #77 (line in Coconut source)


    return _coconut_tail_call_of(Snippet)(_joined(  #74 (line in Coconut source)
        (piece for part in _coconut_where_parts_0 for piece in _pieces(make_scope(scopes, names), part))  #75 (line in Coconut source)
        ) + ((" ",) if _coconut_where_ends_with_space_0 else ()))  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sql)  #67 (line in Coconut source)


def _joined(pieces: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #80 (line in Coconut source)
    """Pieces, with those of only SQL after each other in one."""  #81 (line in Coconut source)
    return reduce(  #82 (line in Coconut source)
        lambda done, piece: (  #83 (line in Coconut source)
            (*done[:-1], done[-1] + piece)  #84 (line in Coconut source)
            if done and (_coconut.isinstance)(done[-1], str) and (_coconut.isinstance)(piece, str)  #85 (line in Coconut source)
            else (*done, piece)),  #86 (line in Coconut source)
        pieces,  #88 (line in Coconut source)
        T.cast(T.Any, ()))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #80 (line in Coconut source)


def _pieces(scope: Scope, part: Token) -> T.Tuple[T.Any, ...]:  #93 (line in Coconut source)
    """What a token stands for."""  #94 (line in Coconut source)
    _coconut_where_found_0 = (  #96 (line in Coconut source)
        param(_value(scope, part.text)).pieces if part.kind == "param"  #97 (line in Coconut source)
        else _value(scope, part.text).pieces if part.kind == "splice"  #98 (line in Coconut source)
        else (part.text,))  #99 (line in Coconut source)


    return (" ", *_coconut_where_found_0) if part.spaced else _coconut_where_found_0  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #93 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _value(scope: Scope, text: str) -> T.Any:  #103 (line in Coconut source)
    return _coconut_tail_call_of(derefValue)(scope, _deref(text))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #103 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _deref(text: str) -> T.Any:  #107 (line in Coconut source)
    _coconut_where_found_1 = parse(parseDeref, text, text.strip())  #109 (line in Coconut source)


    if _coconut_where_found_1:  #108 (line in Coconut source)
        return _coconut_where_found_1.x  #108 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"in {text!r}: {_coconut_where_found_1.x}")  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deref)  #107 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    def _one_columns(x: T.Any) -> _coconut.typing.Sequence[T.Any]:  #112 (line in Coconut source)
        """A value's parts, for toTable."""  #112 (line in Coconut source)

        _coconut_case_x_0 = x  #115 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_0, tuple):  #115 (line in Coconut source)
            return tuple(_coconut_case_x_0)  #115 (line in Coconut source)
        return (x,)  #116 (line in Coconut source)


else:  #112 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Sequence[T.Any]'})  #112 (line in Coconut source)
    def _one_columns(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """A value's parts, for toTable."""  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                if (_coconut.isinstance)(x, tuple):  #115 (line in Coconut source)

                    return tuple(x)  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_0 = False  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #116 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)

                return (x,)  #116 (line in Coconut source)



        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one_columns', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




@_coconut_tco  #119 (line in Coconut source)
def toTable(rows: _coconut.typing.Iterable[T.Any], tp: T.Any=None) -> Sql:  #119 (line in Coconut source)
    """
    toTable :: EncodeRow a => [a] -> Sql
    -- a table of these rows, each a tuple or a value of a data type, to
    --  select from. It's sent as an array for each column, in one statement
    --  for any number of rows. tp is the rows' type, which is needed if there
    --  might not be any:

        sql("insert into points select * from ^{rows}", rows=toTable(points, Point))
    """  #128 (line in Coconut source)
    found = [*rows,]  #129 (line in Coconut source)
    types = (  #130 (line in Coconut source)
        _row_types(tp) if tp is not None  #131 (line in Coconut source)
        else [None for _ in _one_columns(found[0])] if found  #132 (line in Coconut source)
        else error("toTable needs the type of its rows if there aren't any"))  #133 (line in Coconut source)
    columns = list(zip(*map(_one_columns, found))) if found else [() for _ in types]  #135 (line in Coconut source)
    return _coconut_tail_call_of(_concat)(  #136 (line in Coconut source)
        _piece("unnest("), *(  #137 (line in Coconut source)
            piece for i, (column_type, xs) in enumerate(zip(types, columns))  #139 (line in Coconut source)
            for piece in (  #140 (line in Coconut source)
                *((_piece(", "),) if i else ()),  #141 (line in Coconut source)
                _array_param(column_type, [*xs,]))),  #142 (line in Coconut source)
        _piece(")"))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toTable)  #119 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _concat(*pieces: Snippet) -> Snippet:  #149 (line in Coconut source)
    return _coconut_tail_call_of(Snippet)(tuple((part for piece in pieces for part in piece.pieces)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concat)  #149 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _array_param(tp: T.Any, xs: _coconut.typing.Sequence[T.Any]) -> Snippet:  #153 (line in Coconut source)

        if tp is None:  #155 (line in Coconut source)
            return param(xs)  #155 (line in Coconut source)
        return encoderAndParam(  #156 (line in Coconut source)
            NonNullable(_E.foldableArray(defaultParam(tp))), xs)  #157 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('0 tp, xs', {"tp": 'T.Any', "xs": '_coconut.typing.Sequence[T.Any]', "return": 'Snippet'})  #153 (line in Coconut source)
    def _array_param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                if _coconut_match_args[0] is None:  #155 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #155 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_2  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #155 (line in Coconut source)

                return _coconut_tail_call_of(param)(xs)  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #156 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #156 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #156 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #156 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #156 (line in Coconut source)

                return _coconut_tail_call_of(encoderAndParam)(  #156 (line in Coconut source)
                    NonNullable(_E.foldableArray(defaultParam(tp))), xs)  #157 (line in Coconut source)



        if _coconut_match_check_1 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _array_param', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




def _row_types(tp: T.Any) -> _coconut.typing.Sequence[T.Any]:  #161 (line in Coconut source)
    """The types of a row's columns."""  #162 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #168 (line in Coconut source)


    # Statements:


    return (_coconut_where_args_0 if  #163 (line in Coconut source)
        _coconut_where_origin_0 is tuple  #164 (line in Coconut source)
        else [*field_types(_coconut_where_origin_0, _coconut_where_args_0).values(),] if _is_record(_coconut_where_origin_0)  #165 (line in Coconut source)
        else [tp,])  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row_types)  #161 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def interp(prepared: bool, query: Sql, tp: TypeForm[_coconut_typevar_A_0]) -> Statement[Unit, _coconut_typevar_A_0]:  #174 (line in Coconut source)
    """
    interp :: DecodeResult b => Bool -> Sql -> Statement () b
    -- a statement, whether it's to be prepared, and with results of type tp
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(interpWith)(prepared, decodeResult(tp), query)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interp)  #174 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def interpFoldl(  #182 (line in Coconut source)
    prepared: bool,  #183 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_A_1], _coconut_typevar_B_0],  #184 (line in Coconut source)
    init: _coconut_typevar_B_0,  #185 (line in Coconut source)
    query: Sql,  #186 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1]  #187 (line in Coconut source)
    ) -> Statement[Unit, _coconut_typevar_B_0]:  #188 (line in Coconut source)
    """
    interpFoldl :: DecodeRow a => Bool -> (b -> a -> b) -> b -> Sql -> Statement () b
    -- a fold of the rows, each of type tp
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(interpWith)(prepared, _D.foldlRows(func, init, decodeRow(tp)), query)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpFoldl)  #182 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def interpWith(  #196 (line in Coconut source)
    prepared: bool,  #197 (line in Coconut source)
    decoder: _D.Result[_coconut_typevar_A_2],  #198 (line in Coconut source)
    query: Sql  #199 (line in Coconut source)
    ) -> Statement[Unit, _coconut_typevar_A_2]:  #200 (line in Coconut source)
    """
    interpWith :: Bool -> Result b -> Sql -> Statement () b
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(Statement)(toSql(query), encoder_of(query), decoder, prepared)  #204 (line in Coconut source)


# Decoders:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpWith)  #196 (line in Coconut source)


def _float(bs: bytes) -> float:  #210 (line in Coconut source)
    return _struct.unpack(">d" if len(bs) == 8 else ">f", bs)[0]  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float)  #210 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def _also(decoder: _D.Value[T.Any], *names: str) -> _D.Value[T.Any]:  #213 (line in Coconut source)
    """A decoder that also reads some other types."""  #214 (line in Coconut source)
    return _coconut_tail_call_of(decoder._replace)(also=tuple((TYPES[name][0] for name in names)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_also)  #213 (line in Coconut source)


_any_text = _also(_D.text, "varchar", "bpchar", "name", "unknown")  #218 (line in Coconut source)

_any_float = _D.Value(  #220 (line in Coconut source)
    _D.float8.tp, (), const(_Binary.Value(_float)), (TYPES["float4"][0],))  #221 (line in Coconut source)

#: the decoder of each type, of which the first one that fits is taken, with
#: what makes the type's values
_DECODERS: T.Tuple[(_coconut.typing.Tuple[T.Any, _D.Value[T.Any]]), ...] = (  #226 (line in Coconut source)
    (bool, _D.bool),  #227 (line in Coconut source)
    (Int16, _D.int2.__fmap__(Int16)),  #228 (line in Coconut source)
    (Int32, _also(_D.int4, "int2").__fmap__(Int32)),  #229 (line in Coconut source)
    (Int64, _also(_D.int8, "int2", "int4").__fmap__(Int64)),  #230 (line in Coconut source)
    (int, _also(_D.int8, "int2", "int4")),  #231 (line in Coconut source)
    (float, _any_float),  #232 (line in Coconut source)
    (str, _any_text),  #233 (line in Coconut source)
    (bytes, _D.bytea),  #234 (line in Coconut source)
    (Scientific, _D.numeric),  #235 (line in Coconut source)
    (UTCTime, _D.timestamptz),  #236 (line in Coconut source)
    (UUID, _D.uuid),  #237 (line in Coconut source)
    (Day, _D.date),  #238 (line in Coconut source)
    (DiffTime, _D.interval),  #239 (line in Coconut source)
    (TimeOfDay, _D.time),  #240 (line in Coconut source)
    (LocalTime, _D.timestamp),  #241 (line in Coconut source)
    (AddrRange, _D.inet),  #242 (line in Coconut source)
    (_JSON, _D.jsonb))  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def decodeValue(tp: TypeForm[_coconut_typevar_A_3]) -> _D.Value[_coconut_typevar_A_3]:  #247 (line in Coconut source)
    """
    decodeValue :: DecodeValue a => Value a
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_decoder)(*type_parts(tp))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeValue)  #247 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def _decoder(origin: T.Any, args: T.Tuple[T.Any, ...]) -> _D.Value[T.Any]:  #254 (line in Coconut source)

        _coconut_case_origin_0 = origin  #256 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__decodeValue__"):  #256 (line in Coconut source)
            return method(_coconut_case_origin_0, "__decodeValue__")(*args)  #257 (line in Coconut source)
        _coconut_case_item_0 = origin  #258 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #258 (line in Coconut source)
        _coconut_case_item_1 = args  #258 (line in Coconut source)
        if _coconut.bool():  #258 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #258 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #258 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #258 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #258 (line in Coconut source)
            return _D.timetz  #258 (line in Coconut source)
        _coconut_case_item_4 = origin  #259 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #259 (line in Coconut source)
        _coconut_case_item_5 = args  #259 (line in Coconut source)
        if _coconut.bool():  #259 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #259 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #259 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #259 (line in Coconut source)
            tp = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #259 (line in Coconut source)
            return _D.array(_dimensions(tuple, tp))  #259 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #260 (line in Coconut source)
        if _is_list(_coconut_case_origin_1, args):  #260 (line in Coconut source)
            return _D.array(_dimensions(list, args[0]))  #260 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #261 (line in Coconut source)
        found = next(  #262 (line in Coconut source)
            (decoder for cls, decoder in _DECODERS if _is_kind_of(_coconut_case_origin_2, cls)), None)  #263 (line in Coconut source)
        return (error(  #265 (line in Coconut source)
            f"no decoder for {getattr(_coconut_case_origin_2, '__name__', _coconut_case_origin_2)!r}: give it a __decodeValue__") if  #266 (line in Coconut source)
            found is None else found)  #265 (line in Coconut source)


else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_D.Value[T.Any]'})  #254 (line in Coconut source)
    def _decoder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #254 (line in Coconut source)
        if not _coconut_match_check_2:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #256 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #256 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_5  #256 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_6  #256 (line in Coconut source)
                if not _coconut_match_kwargs:  #256 (line in Coconut source)
                    _coconut_match_check_2 = True  #256 (line in Coconut source)
            if _coconut_match_check_2:  #256 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #256 (line in Coconut source)
                args = _coconut_match_set_name_args  #256 (line in Coconut source)
                if (defines)(origin, "__decodeValue__"):  #256 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__decodeValue__"))(*args)  #257 (line in Coconut source)
                else:  #256 (line in Coconut source)
                    _coconut_match_check_2 = False  #256 (line in Coconut source)

        if not _coconut_match_check_2:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 2:  #258 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #258 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #258 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[0] == TimeOfDay) and (_coconut_match_temp_7[1] == TimeZone):  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_2 = True  #258 (line in Coconut source)
            if _coconut_match_check_2:  #258 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #258 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (==TimeOfDay, ==TimeZone))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #258 (line in Coconut source)

                return _D.timetz  #258 (line in Coconut source)

        if not _coconut_match_check_2:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 2:  #259 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #259 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #259 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #259 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_8[0]  #259 (line in Coconut source)
                        if _coconut_match_temp_8[1] == ...:  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_2 = True  #259 (line in Coconut source)
            if _coconut_match_check_2:  #259 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #259 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #259 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==...))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #259 (line in Coconut source)

                return _coconut_tail_call_of(_D.array)(_dimensions(tuple, tp))  #259 (line in Coconut source)

        if not _coconut_match_check_2:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #260 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #260 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_9  #260 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_2 = True  #260 (line in Coconut source)
            if _coconut_match_check_2:  #260 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #260 (line in Coconut source)
                args = _coconut_match_set_name_args  #260 (line in Coconut source)
                if _is_list(origin, args):  #260 (line in Coconut source)

                    return _coconut_tail_call_of(_D.array)(_dimensions(list, args[0]))  #260 (line in Coconut source)
                else:  #260 (line in Coconut source)
                    _coconut_match_check_2 = False  #260 (line in Coconut source)

        if not _coconut_match_check_2:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_2 = True  #261 (line in Coconut source)
            if _coconut_match_check_2:  #261 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #261 (line in Coconut source)

                found = next(  #262 (line in Coconut source)
                    (decoder for cls, decoder in _DECODERS if _is_kind_of(origin, cls)), None)  #263 (line in Coconut source)
                if found is None:  #265 (line in Coconut source)
                    return _coconut_tail_call_of(error)(  #265 (line in Coconut source)
                        f"no decoder for {getattr(origin, '__name__', origin)!r}: give it a __decodeValue__")  #266 (line in Coconut source)
                return found  #265 (line in Coconut source)



        if _coconut_match_check_2 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decoder', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




@_coconut_tco  #270 (line in Coconut source)
def _dimensions(make: T.Any, tp: T.Any) -> _D.Array[T.Any]:  #270 (line in Coconut source)
    """The array of a list of these."""  #271 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #276 (line in Coconut source)
    _coconut_where_is_nested_0 = not (defines)(_coconut_where_origin_1, "__decodeValue__") and _is_list(_coconut_where_origin_1, _coconut_where_args_1)  #277 (line in Coconut source)


    return _coconut_tail_call_of(_D.dimension)(make, (  #272 (line in Coconut source)
        _dimensions(tuple if _coconut_where_origin_1 is tuple else list, _coconut_where_args_1[0]) if  #273 (line in Coconut source)
        _coconut_where_is_nested_0 else _D.element(decodeField(tp))))  #274 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dimensions)  #270 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #280 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def decodeField(tp: TypeForm[_coconut_typevar_A_4]) -> NullableOrNot[_D.Value[_coconut_typevar_A_4]]:  #280 (line in Coconut source)
    """
    decodeField :: DecodeField a => NullableOrNot Value a
    -- of a Maybe, what can be NULL; so can A?, which is None then
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_field)(*type_parts(tp))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeField)  #280 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def _field(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #288 (line in Coconut source)

        _coconut_case_item_7 = origin  #290 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #290 (line in Coconut source)
        _coconut_case_item_8 = args  #290 (line in Coconut source)
        if _coconut.bool():  #290 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence)  #290 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 1  #290 (line in Coconut source)
            tp = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #290 (line in Coconut source)
            return Nullable(decodeValue(tp))  #290 (line in Coconut source)
        _coconut_case_item_9 = origin  #291 (line in Coconut source)
        if _coconut.bool():  #291 (line in Coconut source)
            if type(None) in args:  #291 (line in Coconut source)
                return error(f"a column that can be NULL is a Maybe, not {args[0]!r} or None")  #292 (line in Coconut source)
        return NonNullable(_decoder(origin, args))  #293 (line in Coconut source)


else:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #288 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #288 (line in Coconut source)
        if not _coconut_match_check_3:  #290 (line in Coconut source)
            if _coconut_match_args_len == 2:  #290 (line in Coconut source)
                if _coconut_match_args[0] == Maybe:  #290 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #290 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 1):  #290 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_11[0]  #290 (line in Coconut source)
                        if not _coconut_match_kwargs:  #290 (line in Coconut source)
                            _coconut_match_check_3 = True  #290 (line in Coconut source)
            if _coconut_match_check_3:  #290 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #290 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #290 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Maybe, (tp,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #290 (line in Coconut source)

                return _coconut_tail_call_of(Nullable)(decodeValue(tp))  #290 (line in Coconut source)

        if not _coconut_match_check_3:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #291 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #291 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_12  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_3 = True  #291 (line in Coconut source)
            if _coconut_match_check_3:  #291 (line in Coconut source)
                args = _coconut_match_set_name_args  #291 (line in Coconut source)
                if type(None) in args:  #291 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"a column that can be NULL is a Maybe, not {args[0]!r} or None")  #292 (line in Coconut source)
                else:  #291 (line in Coconut source)
                    _coconut_match_check_3 = False  #291 (line in Coconut source)

        if not _coconut_match_check_3:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #293 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #293 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_13  #293 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_3 = True  #293 (line in Coconut source)
            if _coconut_match_check_3:  #293 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #293 (line in Coconut source)
                args = _coconut_match_set_name_args  #293 (line in Coconut source)

                return _coconut_tail_call_of(NonNullable)(_decoder(origin, args))  #293 (line in Coconut source)



        if _coconut_match_check_3 is False:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def decodeRow(tp: TypeForm[_coconut_typevar_A_5]) -> _D.Row[_coconut_typevar_A_5]:  #296 (line in Coconut source)
    """
    decodeRow :: DecodeRow a => Row a
    -- a tuple or a data type from as many columns as it has fields, or
    --  anything else from one
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_row)(tp, *type_parts(tp))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeRow)  #296 (line in Coconut source)


def _is_record(origin: T.Any) -> bool:  #305 (line in Coconut source)
    """Whether a type's values are made from several columns."""  #306 (line in Coconut source)
    return (  #307 (line in Coconut source)
        (py_isinstance)(origin, type) and  #308 (line in Coconut source)
        _coconut.issubclass(origin, tuple)  #309 (line in Coconut source)
        and hasattr(origin, "_fields")  #310 (line in Coconut source)
        and not any((_is_kind_of(origin, cls) for cls, _ in _DECODERS)))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_record)  #305 (line in Coconut source)


if TYPE_CHECKING:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    def _row(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _D.Row[T.Any]:  #315 (line in Coconut source)

        _coconut_case_origin_3 = origin  #317 (line in Coconut source)
        if (defines)(_coconut_case_origin_3, "__decodeRow__"):  #317 (line in Coconut source)
            return method(_coconut_case_origin_3, "__decodeRow__")(*args)  #318 (line in Coconut source)
        _coconut_case_item_10 = origin  #319 (line in Coconut source)
        if _coconut.bool():  #319 (line in Coconut source)
            if not ... in args and args != (TimeOfDay, TimeZone):  #319 (line in Coconut source)
                return _in_turn(args, lambda *xs: xs)  #320 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #321 (line in Coconut source)
        if _is_record(_coconut_case_origin_4) and not (defines)(_coconut_case_origin_4, "__decodeValue__"):  #325 (line in Coconut source)
            return _in_turn(field_types(_coconut_case_origin_4, args).values(), _coconut_case_origin_4)  #327 (line in Coconut source)
        return _D.column(decodeField(tp))  #328 (line in Coconut source)


else:  #315 (line in Coconut source)
    @_coconut_tco  #315 (line in Coconut source)
    @_coconut_match_params('0 tp, origin, args', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_D.Row[T.Any]'})  #315 (line in Coconut source)
    def _row(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #315 (line in Coconut source)
        if not _coconut_match_check_4:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #317 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #317 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #317 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #317 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_4 = True  #317 (line in Coconut source)
            if _coconut_match_check_4:  #317 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #317 (line in Coconut source)
                args = _coconut_match_set_name_args  #317 (line in Coconut source)
                if (defines)(origin, "__decodeRow__"):  #317 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__decodeRow__"))(*args)  #318 (line in Coconut source)
                else:  #317 (line in Coconut source)
                    _coconut_match_check_4 = False  #317 (line in Coconut source)

        if not _coconut_match_check_4:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #319 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #319 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_17  #319 (line in Coconut source)
                    if not _coconut_match_kwargs:  #319 (line in Coconut source)
                        _coconut_match_check_4 = True  #319 (line in Coconut source)
            if _coconut_match_check_4:  #319 (line in Coconut source)
                args = _coconut_match_set_name_args  #319 (line in Coconut source)
                if not ... in args and args != (TimeOfDay, TimeZone):  #319 (line in Coconut source)

                    return _coconut_tail_call_of(_in_turn)(args, lambda *xs: xs)  #320 (line in Coconut source)
                else:  #319 (line in Coconut source)
                    _coconut_match_check_4 = False  #319 (line in Coconut source)

        if not _coconut_match_check_4:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #321 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #321 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #321 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_19  #321 (line in Coconut source)
                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                    _coconut_match_check_4 = True  #321 (line in Coconut source)
            if _coconut_match_check_4:  #321 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #321 (line in Coconut source)
                args = _coconut_match_set_name_args  #321 (line in Coconut source)
                if _is_record(origin) and not (defines)(origin, "__decodeValue__"):  #325 (line in Coconut source)

                    return _coconut_tail_call_of(_in_turn)(field_types(origin, args).values(), origin)  #327 (line in Coconut source)
                else:  #325 (line in Coconut source)
                    _coconut_match_check_4 = False  #321 (line in Coconut source)

        if not _coconut_match_check_4:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #328 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_4 = True  #328 (line in Coconut source)
            if _coconut_match_check_4:  #328 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #328 (line in Coconut source)

                return _coconut_tail_call_of(_D.column)(decodeField(tp))  #328 (line in Coconut source)



        if _coconut_match_check_4 is False:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)




@_coconut_tco  #331 (line in Coconut source)
def _in_turn(types: _coconut.typing.Iterable[T.Any], make: T.Any) -> _D.Row[T.Any]:  #331 (line in Coconut source)
    """What make makes from columns of these types."""  #332 (line in Coconut source)
    return _coconut_tail_call_of(reduce(  #333 (line in Coconut source)
        lambda row, tp: row.__fmap__(lambda xs: lambda x: (*xs, x)).__ap__(  #334 (line in Coconut source)
            _D.column(decodeField(tp))),  #335 (line in Coconut source)
        types,  #337 (line in Coconut source)
        _D.Row.__pure__(T.cast(T.Any, ()))  #338 (line in Coconut source)
        ).__fmap__)(lambda xs: make(*xs))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #331 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def decodeResult(tp: TypeForm[_coconut_typevar_A_6]) -> _D.Result[_coconut_typevar_A_6]:  #342 (line in Coconut source)
    """
    decodeResult :: DecodeResult a => Result a
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(_result)(*type_parts(tp))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeResult)  #342 (line in Coconut source)


if TYPE_CHECKING:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    def _result(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #349 (line in Coconut source)

        _coconut_case_origin_5 = origin  #351 (line in Coconut source)
        if (defines)(_coconut_case_origin_5, "__decodeResult__"):  #351 (line in Coconut source)
            return method(_coconut_case_origin_5, "__decodeResult__")(*args)  #352 (line in Coconut source)
        _coconut_case_item_11 = origin  #353 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #353 (line in Coconut source)
        _coconut_case_item_12 = args  #353 (line in Coconut source)
        if _coconut.bool():  #353 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #353 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 1  #353 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #353 (line in Coconut source)
            return _D.rowMaybe(decodeRow(_coconut_case_tp_0))  #353 (line in Coconut source)
        _coconut_case_item_13 = origin  #354 (line in Coconut source)
        _coconut_case_item_14 = args  #354 (line in Coconut source)
        if _coconut.bool():  #354 (line in Coconut source)
            return _D.noResult  #354 (line in Coconut source)
        _coconut_case_item_15 = origin  #355 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #355 (line in Coconut source)
        _coconut_case_item_16 = args  #355 (line in Coconut source)
        if _coconut.bool():  #355 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #355 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #355 (line in Coconut source)
            _coconut_case_item_17 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #355 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_16[0]  # pyright: ignore[reportGeneralTypeIssues]  #355 (line in Coconut source)
            return _D.rowVector(decodeRow(_coconut_case_tp_1))  #355 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #356 (line in Coconut source)
        if _is_list(_coconut_case_origin_6, args):  #356 (line in Coconut source)
            return _D.rowList(decodeRow(args[0]))  #356 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #357 (line in Coconut source)
        return error(  #357 (line in Coconut source)
            f"{getattr(_coconut_case_origin_7, '__name__', _coconut_case_origin_7)!r} doesn't say how many rows there are: is it OneRow[…]?")  #358 (line in Coconut source)


# What says more about a type:


else:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'T.Any'})  #349 (line in Coconut source)
    def _result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #349 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #349 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #349 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #349 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #349 (line in Coconut source)
        if not _coconut_match_check_5:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #351 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #351 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_20  #351 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_21  #351 (line in Coconut source)
                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                    _coconut_match_check_5 = True  #351 (line in Coconut source)
            if _coconut_match_check_5:  #351 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #351 (line in Coconut source)
                args = _coconut_match_set_name_args  #351 (line in Coconut source)
                if (defines)(origin, "__decodeResult__"):  #351 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__decodeResult__"))(*args)  #352 (line in Coconut source)
                else:  #351 (line in Coconut source)
                    _coconut_match_check_5 = False  #351 (line in Coconut source)

        if not _coconut_match_check_5:  #353 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #353 (line in Coconut source)
            if _coconut_match_args_len == 2:  #353 (line in Coconut source)
                if _coconut_match_args[0] == Maybe:  #353 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #353 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 1):  #353 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_22[0]  #353 (line in Coconut source)
                        if not _coconut_match_kwargs:  #353 (line in Coconut source)
                            _coconut_match_check_5 = True  #353 (line in Coconut source)
            if _coconut_match_check_5:  #353 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #353 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #353 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Maybe, (tp,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #353 (line in Coconut source)

                return _coconut_tail_call_of(_D.rowMaybe)(decodeRow(tp))  #353 (line in Coconut source)

        if not _coconut_match_check_5:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 2:  #354 (line in Coconut source)
                if (_coconut_match_args[0] == tuple) and (_coconut_match_args[1] == ()):  #354 (line in Coconut source)
                    if not _coconut_match_kwargs:  #354 (line in Coconut source)
                        _coconut_match_check_5 = True  #354 (line in Coconut source)
            if _coconut_match_check_5:  #354 (line in Coconut source)

                return _D.noResult  #354 (line in Coconut source)

        if not _coconut_match_check_5:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #355 (line in Coconut source)
            if _coconut_match_args_len == 2:  #355 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #355 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #355 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 2):  #355 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_23[0]  #355 (line in Coconut source)
                        if _coconut_match_temp_23[1] == ...:  #355 (line in Coconut source)
                            if not _coconut_match_kwargs:  #355 (line in Coconut source)
                                _coconut_match_check_5 = True  #355 (line in Coconut source)
            if _coconut_match_check_5:  #355 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #355 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #355 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==...))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #355 (line in Coconut source)

                return _coconut_tail_call_of(_D.rowVector)(decodeRow(tp))  #355 (line in Coconut source)

        if not _coconut_match_check_5:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #356 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #356 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_24  #356 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_25  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_5 = True  #356 (line in Coconut source)
            if _coconut_match_check_5:  #356 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #356 (line in Coconut source)
                args = _coconut_match_set_name_args  #356 (line in Coconut source)
                if _is_list(origin, args):  #356 (line in Coconut source)

                    return _coconut_tail_call_of(_D.rowList)(decodeRow(args[0]))  #356 (line in Coconut source)
                else:  #356 (line in Coconut source)
                    _coconut_match_check_5 = False  #356 (line in Coconut source)

        if not _coconut_match_check_5:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #357 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #357 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_5 = True  #357 (line in Coconut source)
            if _coconut_match_check_5:  #357 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #357 (line in Coconut source)

                return _coconut_tail_call_of(error)(  #357 (line in Coconut source)
                    f"{getattr(origin, '__name__', origin)!r} doesn't say how many rows there are: is it OneRow[…]?")  #358 (line in Coconut source)






        if _coconut_match_check_5 is False:  #349 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _result', _coconut_match_args, _coconut_match_kwargs)  #349 (line in Coconut source)




_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #365 (line in Coconut source)
if TYPE_CHECKING:  #365 (line in Coconut source)
    class _coconut_data_fields_OneRow(_coconut.typing.Tuple['_coconut_typevar_A_7'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #365 (line in Coconut source)
        __match_args__ = ('getOneRow',)  #365 (line in Coconut source)
        def __new__(cls, getOneRow: '_coconut_typevar_A_7'):  #365 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def getOneRow(self) -> '_coconut_typevar_A_7':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
else:  #365 (line in Coconut source)
    class _coconut_data_fields_OneRow(_coconut.NamedTuple("OneRow", [("getOneRow", '_coconut_typevar_A_7')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #365 (line in Coconut source)
        __slots__ = ()  #365 (line in Coconut source)
class OneRow(_coconut_data_fields_OneRow[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #365 (line in Coconut source)
    """
    newtype OneRow a = OneRow { getOneRow :: a }
    -- a result of exactly one row
    """  #369 (line in Coconut source)

    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('getOneRow',)  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        getOneRow: _coconut_typevar_A_7  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOneRow,) = _coconut.data_field_getters(1)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)

    @staticmethod  #371 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def __decodeResult__(tp: T.Any) -> _D.Result[T.Any]:  #372 (line in Coconut source)
        return _coconut_tail_call_of(_D.singleRow(decodeRow(tp)).__fmap__)(OneRow)  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOneRow',))  #373 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #376 (line in Coconut source)
if TYPE_CHECKING:  #376 (line in Coconut source)
    class _coconut_data_fields_OneColumn(_coconut.typing.Tuple['_coconut_typevar_A_8'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_8]):  #376 (line in Coconut source)
        __match_args__ = ('getOneColumn',)  #376 (line in Coconut source)
        def __new__(cls, getOneColumn: '_coconut_typevar_A_8'):  #376 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #376 (line in Coconut source)
        @_coconut.property  #376 (line in Coconut source)
        def getOneColumn(self) -> '_coconut_typevar_A_8':  #376 (line in Coconut source)
            raise _coconut.NotImplementedError()  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    class _coconut_data_fields_OneColumn(_coconut.NamedTuple("OneColumn", [("getOneColumn", '_coconut_typevar_A_8')]), _coconut.typing.Generic[_coconut_typevar_A_8]):  #376 (line in Coconut source)
        __slots__ = ()  #376 (line in Coconut source)
class OneColumn(_coconut_data_fields_OneColumn[_coconut_typevar_A_8], _coconut.typing.Generic[_coconut_typevar_A_8]):  #376 (line in Coconut source)
    """
    newtype OneColumn a = OneColumn { getOneColumn :: a }
    -- a row of one column, which a type like int is here by itself, but a data
    --  type isn't
    """  #381 (line in Coconut source)

    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ('getOneColumn',)  #376 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        getOneColumn: _coconut_typevar_A_8  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getOneColumn,) = _coconut.data_field_getters(1)  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)

    @staticmethod  #383 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def __decodeRow__(tp: T.Any) -> _D.Row[T.Any]:  #384 (line in Coconut source)
        return _coconut_tail_call_of(_D.column(decodeField(tp)).__fmap__)(OneColumn)  #385 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getOneColumn',))  #385 (line in Coconut source)

@deriving(Ord)  #388 (line in Coconut source)
class RowsAffected(_coconut.NamedTuple("RowsAffected", [("getRowsAffected", 'int')])):  #389 (line in Coconut source)
    """
    newtype RowsAffected = RowsAffected { getRowsAffected :: Int64 }
    """  #392 (line in Coconut source)

    __slots__ = ()  #389 (line in Coconut source)
    _coconut_is_data = True  #389 (line in Coconut source)
    __match_args__ = ('getRowsAffected',)  #389 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
    def __eq__(self, other):  #389 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
    def __hash__(self):  #389 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
    if not TYPE_CHECKING:  #389 (line in Coconut source)
        getRowsAffected: int  #389 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getRowsAffected,) = _coconut.data_field_getters(1)  #389 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)

    @staticmethod  #394 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    def __decodeResult__() -> _D.Result[T.Any]:  #395 (line in Coconut source)
        return _coconut_tail_call_of(_D.rowsAffected.__fmap__)(RowsAffected)  #395 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getRowsAffected',))  #395 (line in Coconut source)

_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #398 (line in Coconut source)
if TYPE_CHECKING:  #398 (line in Coconut source)
    class _coconut_data_fields_CompositeValue(_coconut.typing.Tuple['_coconut_typevar_A_9'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_9]):  #398 (line in Coconut source)
        __match_args__ = ('value',)  #398 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_9'):  #398 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #398 (line in Coconut source)
        @_coconut.property  #398 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_9':  #398 (line in Coconut source)
            raise _coconut.NotImplementedError()  #398 (line in Coconut source)
else:  #398 (line in Coconut source)
    class _coconut_data_fields_CompositeValue(_coconut.NamedTuple("CompositeValue", [("value", '_coconut_typevar_A_9')]), _coconut.typing.Generic[_coconut_typevar_A_9]):  #398 (line in Coconut source)
        __slots__ = ()  #398 (line in Coconut source)
class CompositeValue(_coconut_data_fields_CompositeValue[_coconut_typevar_A_9], _coconut.typing.Generic[_coconut_typevar_A_9]):  #398 (line in Coconut source)
    """
    newtype CompositeValue a = CompositeValue a
    -- a tuple, or a value of a data type, in one column, as row(1, 'a') makes
    --  it. Another type reads itself so with

        @staticmethod
        def __decodeValue__() = decodeComposite(Point)
    """  #406 (line in Coconut source)

    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ('value',)  #398 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        value: _coconut_typevar_A_9  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #398 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)

    @staticmethod  #408 (line in Coconut source)
    @_coconut_tco  #409 (line in Coconut source)
    def __decodeValue__(tp: T.Any) -> _D.Value[T.Any]:  #409 (line in Coconut source)
        return _coconut_tail_call_of(decodeComposite(tp).__fmap__)(CompositeValue)  #410 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #410 (line in Coconut source)

_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def decodeComposite(tp: TypeForm[_coconut_typevar_A_10]) -> _D.Value[_coconut_typevar_A_10]:  #413 (line in Coconut source)
    """What CompositeValue has in it. (In Haskell, a type derives it via that)"""  #414 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where___0 = type_parts(tp)  #422 (line in Coconut source)


    return _coconut_tail_call_of(_D.record(reduce(  #415 (line in Coconut source)
        lambda fields, field_type: fields.__fmap__(lambda xs: lambda x: (*xs, x)).__ap__(  #416 (line in Coconut source)
            _D.field(decodeField(field_type))),  #417 (line in Coconut source)
        _row_types(tp),  #419 (line in Coconut source)
        _D.Composite.__pure__(T.cast(T.Any, ()))  #420 (line in Coconut source)
        )).__fmap__)(lambda xs: xs if _coconut_where_origin_2 is tuple else _coconut_where_origin_2(*xs))  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeComposite)  #413 (line in Coconut source)


class Json(_coconut.NamedTuple("Json", [("value", '_JSON')])):  #425 (line in Coconut source)
    """
    newtype Json = Json Value
    -- an Aeson Value in a json, rather than a jsonb
    """  #429 (line in Coconut source)

    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ('value',)  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        value: _JSON  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)

    @staticmethod  #431 (line in Coconut source)
    @_coconut_tco  #432 (line in Coconut source)
    def __encodeValue__() -> _E.Value[T.Any]:  #432 (line in Coconut source)
        return _coconut_tail_call_of(_E.json.__contramap__)(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")))  #432 (line in Coconut source)


    @staticmethod  #434 (line in Coconut source)
    @_coconut_tco  #435 (line in Coconut source)
    def __decodeValue__() -> _D.Value[T.Any]:  #435 (line in Coconut source)
        return _coconut_tail_call_of(_D.json.__fmap__)(Json)  #435 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #435 (line in Coconut source)

class Jsonb(_coconut.NamedTuple("Jsonb", [("value", '_JSON')])):  #438 (line in Coconut source)
    """
    newtype Jsonb = Jsonb Value
    """  #441 (line in Coconut source)

    __slots__ = ()  #438 (line in Coconut source)
    _coconut_is_data = True  #438 (line in Coconut source)
    __match_args__ = ('value',)  #438 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #438 (line in Coconut source)
    def __eq__(self, other):  #438 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #438 (line in Coconut source)
    def __hash__(self):  #438 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #438 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        value: _JSON  #438 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #438 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #438 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #438 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #438 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #438 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #438 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #438 (line in Coconut source)

    @staticmethod  #443 (line in Coconut source)
    @_coconut_tco  #444 (line in Coconut source)
    def __encodeValue__() -> _E.Value[T.Any]:  #444 (line in Coconut source)
        return _coconut_tail_call_of(_E.jsonb.__contramap__)(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")))  #444 (line in Coconut source)


    @staticmethod  #446 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def __decodeValue__() -> _D.Value[T.Any]:  #447 (line in Coconut source)
        return _coconut_tail_call_of(_D.jsonb.__fmap__)(Jsonb)  #447 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #447 (line in Coconut source)

class JsonBytes(_coconut.NamedTuple("JsonBytes", [("value", 'bytes')])):  #450 (line in Coconut source)
    """
    newtype JsonBytes = JsonBytes ByteString
    -- a json as it's written
    """  #454 (line in Coconut source)

    __slots__ = ()  #450 (line in Coconut source)
    _coconut_is_data = True  #450 (line in Coconut source)
    __match_args__ = ('value',)  #450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #450 (line in Coconut source)
    def __eq__(self, other):  #450 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #450 (line in Coconut source)
    def __hash__(self):  #450 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #450 (line in Coconut source)
    if not TYPE_CHECKING:  #450 (line in Coconut source)
        value: bytes  #450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #450 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #450 (line in Coconut source)

    @staticmethod  #456 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def __encodeValue__() -> _E.Value[T.Any]:  #457 (line in Coconut source)
        return _coconut_tail_call_of(_E.jsonBytes.__contramap__)(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")))  #457 (line in Coconut source)


    @staticmethod  #459 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def __decodeValue__() -> _D.Value[T.Any]:  #460 (line in Coconut source)
        return _coconut_tail_call_of(_D.jsonBytes)(_coconut_base_compose(JsonBytes, (Right, 0, False)))  #460 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #460 (line in Coconut source)

class JsonbBytes(_coconut.NamedTuple("JsonbBytes", [("value", 'bytes')])):  #463 (line in Coconut source)
    """
    newtype JsonbBytes = JsonbBytes ByteString
    """  #466 (line in Coconut source)

    __slots__ = ()  #463 (line in Coconut source)
    _coconut_is_data = True  #463 (line in Coconut source)
    __match_args__ = ('value',)  #463 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #463 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #463 (line in Coconut source)
    def __eq__(self, other):  #463 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #463 (line in Coconut source)
    def __hash__(self):  #463 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #463 (line in Coconut source)
    if not TYPE_CHECKING:  #463 (line in Coconut source)
        value: bytes  #463 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #463 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #463 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #463 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #463 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #463 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #463 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #463 (line in Coconut source)

    @staticmethod  #468 (line in Coconut source)
    @_coconut_tco  #469 (line in Coconut source)
    def __encodeValue__() -> _E.Value[T.Any]:  #469 (line in Coconut source)
        return _coconut_tail_call_of(_E.jsonbBytes.__contramap__)(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")))  #469 (line in Coconut source)


    @staticmethod  #471 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def __decodeValue__() -> _D.Value[T.Any]:  #472 (line in Coconut source)
        return _coconut_tail_call_of(_D.jsonbBytes)(_coconut_base_compose(JsonbBytes, (Right, 0, False)))  #472 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #472 (line in Coconut source)

_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #475 (line in Coconut source)
if TYPE_CHECKING:  #475 (line in Coconut source)
    class _coconut_data_fields_AsJson(_coconut.typing.Tuple['_coconut_typevar_A_11'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_11]):  #475 (line in Coconut source)
        __match_args__ = ('value',)  #475 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_11'):  #475 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #475 (line in Coconut source)
        @_coconut.property  #475 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_11':  #475 (line in Coconut source)
            raise _coconut.NotImplementedError()  #475 (line in Coconut source)
else:  #475 (line in Coconut source)
    class _coconut_data_fields_AsJson(_coconut.NamedTuple("AsJson", [("value", '_coconut_typevar_A_11')]), _coconut.typing.Generic[_coconut_typevar_A_11]):  #475 (line in Coconut source)
        __slots__ = ()  #475 (line in Coconut source)
class AsJson(_coconut_data_fields_AsJson[_coconut_typevar_A_11], _coconut.typing.Generic[_coconut_typevar_A_11]):  #475 (line in Coconut source)
    """
    newtype AsJson a = AsJson a
    -- anything that's a FromJSON or ToJSON, in a json
    """  #479 (line in Coconut source)

    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ('value',)  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        value: _coconut_typevar_A_11  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #475 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)

    @staticmethod  #481 (line in Coconut source)
    @_coconut_tco  #482 (line in Coconut source)
    def __encodeValue__(*_: T.Any) -> _E.Value[T.Any]:  #482 (line in Coconut source)
        return _coconut_tail_call_of(_E.jsonBytes.__contramap__)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), (encode, 0, False)))  #483 (line in Coconut source)


    @staticmethod  #485 (line in Coconut source)
    @_coconut_tco  #486 (line in Coconut source)
    def __decodeValue__(tp: T.Any) -> _D.Value[T.Any]:  #486 (line in Coconut source)
        return _coconut_tail_call_of(_D.jsonBytes(_coconut_partial(eitherDecode, tp)).__fmap__)(AsJson)  #487 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #487 (line in Coconut source)

_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #490 (line in Coconut source)
if TYPE_CHECKING:  #490 (line in Coconut source)
    class _coconut_data_fields_AsJsonb(_coconut.typing.Tuple['_coconut_typevar_A_12'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #490 (line in Coconut source)
        __match_args__ = ('value',)  #490 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_12'):  #490 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #490 (line in Coconut source)
        @_coconut.property  #490 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_12':  #490 (line in Coconut source)
            raise _coconut.NotImplementedError()  #490 (line in Coconut source)
else:  #490 (line in Coconut source)
    class _coconut_data_fields_AsJsonb(_coconut.NamedTuple("AsJsonb", [("value", '_coconut_typevar_A_12')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #490 (line in Coconut source)
        __slots__ = ()  #490 (line in Coconut source)
class AsJsonb(_coconut_data_fields_AsJsonb[_coconut_typevar_A_12], _coconut.typing.Generic[_coconut_typevar_A_12]):  #490 (line in Coconut source)
    """
    newtype AsJsonb a = AsJsonb a
    """  #493 (line in Coconut source)

    __slots__ = ()  #490 (line in Coconut source)
    _coconut_is_data = True  #490 (line in Coconut source)
    __match_args__ = ('value',)  #490 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #490 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #490 (line in Coconut source)
    def __eq__(self, other):  #490 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #490 (line in Coconut source)
    def __hash__(self):  #490 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #490 (line in Coconut source)
    if not TYPE_CHECKING:  #490 (line in Coconut source)
        value: _coconut_typevar_A_12  #490 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #490 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #490 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #490 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #490 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #490 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #490 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #490 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #490 (line in Coconut source)

    @staticmethod  #495 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    def __encodeValue__(*_: T.Any) -> _E.Value[T.Any]:  #496 (line in Coconut source)
        return _coconut_tail_call_of(_E.jsonbBytes.__contramap__)(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), (encode, 0, False)))  #497 (line in Coconut source)


    @staticmethod  #499 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    def __decodeValue__(tp: T.Any) -> _D.Value[T.Any]:  #500 (line in Coconut source)
        return _coconut_tail_call_of(_D.jsonbBytes(_coconut_partial(eitherDecode, tp)).__fmap__)(AsJsonb)  #501 (line in Coconut source)


    #: encodeValue :: EncodeValue a => Value a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #501 (line in Coconut source)

encodeValue = valueEncoder  #505 (line in Coconut source)

#: encodeField :: EncodeField a => NullableOrNot Value a
encodeField = defaultParam  #508 (line in Coconut source)


__all__ = [  #511 (line in Coconut source)
    "sql",  #512 (line in Coconut source)
    "Sql",  #513 (line in Coconut source)
    "interp",  #514 (line in Coconut source)
    "interpFoldl",  #515 (line in Coconut source)
    "interpWith",  #516 (line in Coconut source)
    "decodeValue",  #517 (line in Coconut source)
    "decodeField",  #518 (line in Coconut source)
    "decodeRow",  #519 (line in Coconut source)
    "decodeResult",  #520 (line in Coconut source)
    "encodeValue",  #521 (line in Coconut source)
    "encodeField",  #522 (line in Coconut source)
    "OneRow",  #523 (line in Coconut source)
    "OneColumn",  #524 (line in Coconut source)
    "RowsAffected",  #525 (line in Coconut source)
    "Json",  #526 (line in Coconut source)
    "Jsonb",  #527 (line in Coconut source)
    "JsonBytes",  #528 (line in Coconut source)
    "JsonbBytes",  #529 (line in Coconut source)
    "AsJson",  #530 (line in Coconut source)
    "AsJsonb",  #531 (line in Coconut source)
    "CompositeValue",  #532 (line in Coconut source)
    "decodeComposite",  #533 (line in Coconut source)
    "toTable"]  #534 (line in Coconut source)
