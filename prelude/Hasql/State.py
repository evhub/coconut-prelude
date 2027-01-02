#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x55f21529

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/State.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.State: what a session works on, a connection and what it knows, and
how statements are run on it, several at once if need be.

These are plain functions, which are called in masked IO actions, as LibPQ's
own are, and raise a UseProblem for what a session gives as a Left.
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



import hashlib as _hashlib  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Binary  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Connection as _LibPQ  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Format  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Oid  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Param  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Result as _Answer  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Text  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import _bind_and_run  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import _parse  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import _query_text  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import LibPQError  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import packet  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Connection import text  #21 (line in Coconut source)
from prelude.Hasql import Decoders  #22 (line in Coconut source)
from prelude.Hasql import Encoders  #22 (line in Coconut source)
from prelude.Hasql.Decoders import StatementProblem  #23 (line in Coconut source)
from prelude.Hasql.Decoders import serverError  #23 (line in Coconut source)
from prelude.Hasql.Errors import ConnectionError_  #24 (line in Coconut source)
from prelude.Hasql.Errors import ConnectionUseError  #24 (line in Coconut source)
from prelude.Hasql.Errors import LocalConnectionError  #24 (line in Coconut source)
from prelude.Hasql.Errors import MissingTypesSessionError  #24 (line in Coconut source)
from prelude.Hasql.Errors import ScriptSessionError  #24 (line in Coconut source)
from prelude.Hasql.Errors import ServerConnectionError  #24 (line in Coconut source)
from prelude.Hasql.Errors import SessionError  #24 (line in Coconut source)
from prelude.Hasql.Errors import SessionUseError  #24 (line in Coconut source)
from prelude.Hasql.Errors import StatementSessionError  #24 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedRowCountStatementError  #24 (line in Coconut source)
from prelude.Hasql.Errors import UseError  #24 (line in Coconut source)
from prelude.Hasql.Internal import Resolver  #37 (line in Coconut source)
from prelude.Hasql.Internal import TypeInfo  #37 (line in Coconut source)
from prelude.Hasql.Internal import TypeName  #37 (line in Coconut source)
from prelude.Hasql.Statement import Statement  #38 (line in Coconut source)
from prelude.Hasql.Statement import unpreparable  #38 (line in Coconut source)


class UseProblem(Exception):  #41 (line in Coconut source)
    """What ends a session, unless catchError catches it."""  #42 (line in Coconut source)

    def __init__(self, err: UseError) -> None:  #44 (line in Coconut source)
        super().__init__(err)  #45 (line in Coconut source)
        self.err = err  # NOQA (an exception's fields)  #46 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's fields)  #46 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #46 (line in Coconut source)

def _in_session(err: SessionError) -> UseProblem:  #49 (line in Coconut source)
    return UseProblem(SessionUseError(err))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_session)  #49 (line in Coconut source)


def _lost(err: ConnectionError_) -> UseProblem:  #52 (line in Coconut source)
    return UseProblem(ConnectionUseError(err))  #52 (line in Coconut source)


#: a prepared statement is for these types of parameters
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lost)  #52 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    _Key = _coconut.TypeAliasType("_Key", '(_coconut.typing.Tuple[str, T.Tuple[int, ...]])')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', '(_coconut.typing.Tuple[str, T.Tuple[int, ...]])', _coconut.globals())  #56 (line in Coconut source)



class State():  #59 (line in Coconut source)
    """A connection, what it has prepared, and the types that it has asked about."""  #60 (line in Coconut source)
    __slots__ = ("conn", "prepares", "prepared", "types")  #61 (line in Coconut source)

    def __init__(self, conn: _LibPQ, prepares: bool) -> None:  #63 (line in Coconut source)
        self.conn = conn  # NOQA (a connection's state)  #64 (line in Coconut source)
        self.prepares = prepares  # NOQA (a connection's state)  #65 (line in Coconut source)
        self.prepared: frozenset[_Key] = frozenset()  # NOQA (a connection's state)  #66 (line in Coconut source)
        self.types: T.Mapping[TypeName, TypeInfo] = frozendict()  # NOQA (a connection's state)  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (a connection's state)  #67 (line in Coconut source)

def _name(key: _Key) -> bytes:  #70 (line in Coconut source)
    """What a statement is called on the server: always the same, whoever prepares it."""  #71 (line in Coconut source)
    sql, oids = key  #72 (line in Coconut source)
    query = sql.encode()  #73 (line in Coconut source)
    numbers = (len(query).to_bytes(8, "big"), query, len(oids).to_bytes(8, "big"), *(  #74 (line in Coconut source)
        oid.to_bytes(4, "big") for oid in oids))  #75 (line in Coconut source)
    return b"hasql_" + _hashlib.sha256(b"".join(numbers)).hexdigest()[:57].encode()  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #70 (line in Coconut source)


class _Query(_coconut.NamedTuple("_Query", [("stmt", 'Statement[T.Any, T.Any]'), ("params", 'T.Any'), ("key", '_Key'), ("values", '_coconut.typing.Sequence[Param]'), ("prepares", 'bool')])):  #80 (line in Coconut source)
    """A statement with its parameters, ready to be sent."""  #87 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('stmt', 'params', 'key', 'values', 'prepares')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        stmt: Statement[T.Any, T.Any]  #80 (line in Coconut source)
        params: T.Any  #80 (line in Coconut source)
        key: _Key  #80 (line in Coconut source)
        values: _coconut.typing.Sequence[Param]  #80 (line in Coconut source)
        prepares: bool  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stmt, params, key, values, prepares,) = _coconut.data_field_getters(5)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    @_coconut_tco  #89 (line in Coconut source)
    def error(self, total: int, index: int, problem: T.Any) -> UseProblem:  #89 (line in Coconut source)
        return _coconut_tail_call_of(_in_session)(  #89 (line in Coconut source)
            StatementSessionError(  #90 (line in Coconut source)
                total,  #91 (line in Coconut source)
                index,  #92 (line in Coconut source)
                self.stmt.sql,  #93 (line in Coconut source)
                [column.shown(self.params) for column in self.stmt.encoder.columns],  #94 (line in Coconut source)
                self.prepares,  #95 (line in Coconut source)
                problem))  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stmt', 'params', 'key', 'values', 'prepares'))  #89 (line in Coconut source)

def _query(  #101 (line in Coconut source)
    state: State,  #102 (line in Coconut source)
    resolve: Resolver,  #103 (line in Coconut source)
    stmt: Statement[T.Any, T.Any],  #104 (line in Coconut source)
    params: T.Any  #105 (line in Coconut source)
    ) -> _Query:  #106 (line in Coconut source)
    _coconut_where_columns_0 = stmt.encoder.columns  #114 (line in Coconut source)


    return _Query(  #107 (line in Coconut source)
        stmt,  #108 (line in Coconut source)
        params,  #109 (line in Coconut source)
        (stmt.sql, tuple((column.tp.oid(resolve) for column in _coconut_where_columns_0))),  #110 (line in Coconut source)
        [_value(column, resolve, params) for column in _coconut_where_columns_0],  #111 (line in Coconut source)
        state.prepares and stmt.isPrepared)  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query)  #101 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _value(column: T.Any, resolve: Resolver, params: T.Any) -> Param:  #117 (line in Coconut source)
    _coconut_where_bs_0 = column.encoder(resolve)(params)  #119 (line in Coconut source)
    _coconut_where_form_0: Format = Text() if column.is_text else Binary()  #120 (line in Coconut source)


    if _coconut_where_bs_0 is None:  #118 (line in Coconut source)
        return nothing  #118 (line in Coconut source)
    return _coconut_tail_call_of(Just)((Oid(column.tp.oid(resolve)), _coconut_where_bs_0, _coconut_where_form_0))  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #117 (line in Coconut source)


def run_statements(  #123 (line in Coconut source)
    state: State,  #124 (line in Coconut source)
    statements: _coconut.typing.Sequence[(_coconut.typing.Tuple[Statement[T.Any, T.Any], T.Any])]  #125 (line in Coconut source)
    ) -> T.List[T.Any]:  #126 (line in Coconut source)
    """Send statements with their parameters, all at once, for their results."""  #127 (line in Coconut source)
    resolve = _resolver(  #128 (line in Coconut source)
        state, frozenset().union(*(stmt.needs for stmt, _ in statements)))  #129 (line in Coconut source)
    queries = [_query(state, resolve, stmt, params) for stmt, params in statements]  #131 (line in Coconut source)
    fresh = _fresh(state.prepared, queries)  #132 (line in Coconut source)
    answers, prepared = _asked(  #133 (line in Coconut source)
        state, lambda: state.conn.ask_each(_messages(queries, fresh) + packet(b"S", b"")))  #134 (line in Coconut source)
    # (those that were prepared are, also if something failed after that)
    parsed = [query for query, is_new in zip(queries, fresh) if is_new][:prepared]  #137 (line in Coconut source)
    state.prepared |= _coconut.frozenset((query.key for query in parsed if query.prepares))  # NOQA (a connection's state)  #138 (line in Coconut source)
    if answers and answers[-1].failed:  #139 (line in Coconut source)
        _check_connection(state, answers[-1])  #140 (line in Coconut source)
        failed = queries[len(answers) - 1]  #141 (line in Coconut source)
        if answers[-1].diagnostics.get(b"C") == b"42P05":  #142 (line in Coconut source)
            # (someone else has prepared it on this connection)
            state.prepared |= _coconut.frozenset([failed.key])  # NOQA (a connection's state)  #144 (line in Coconut source)
    return [  #145 (line in Coconut source)
        _decoded(resolve, query, answer, len(queries), index)  #146 (line in Coconut source)
        for index, (query, answer) in enumerate(  #147 (line in Coconut source)
            zip(queries, _padded(answers, len(queries))))]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_statements)  #123 (line in Coconut source)


def _padded(answers: T.List[_Answer], size: int) -> _coconut.typing.Iterable[_coconut.typing.Optional[_Answer]]:  #153 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: answers), lambda: (None for _ in range(size - len(answers))))))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #153 (line in Coconut source)


def _fresh(known: frozenset[_Key], queries: _coconut.typing.Sequence[_Query]) -> T.List[bool]:  #157 (line in Coconut source)
    """Which of them have to be parsed first: what isn't prepared, and what's only then prepared."""  #158 (line in Coconut source)
    return [  #159 (line in Coconut source)
        not query.prepares or query.key not in before  #160 (line in Coconut source)
        for query, before in zip(  #161 (line in Coconut source)
            queries, scan((_coconut.operator.or_), (_coconut.frozenset([query.key]) for query in queries), known))]  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fresh)  #157 (line in Coconut source)


def _messages(queries: _coconut.typing.Sequence[_Query], fresh: _coconut.typing.Sequence[bool]) -> bytes:  #167 (line in Coconut source)
    return b"".join(  #168 (line in Coconut source)
        ((_parse(name, query.stmt.sql, [*map(Oid, query.key[1]),]) if is_new else b"")  #169 (line in Coconut source)
        + _bind_and_run(name, query.values, Binary(), b"")  #170 (line in Coconut source)
        for query, is_new in zip(queries, fresh)  #171 (line in Coconut source)
        for name in (_name(query.key) if query.prepares else b"",)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_messages)  #167 (line in Coconut source)


def _decoded(  #176 (line in Coconut source)
    resolve: Resolver,  #177 (line in Coconut source)
    query: _Query,  #178 (line in Coconut source)
    answer: _coconut.typing.Optional[_Answer],  #179 (line in Coconut source)
    total: int,  #180 (line in Coconut source)
    index: int  #181 (line in Coconut source)
    ) -> T.Any:  #182 (line in Coconut source)
    if answer is None:  #183 (line in Coconut source)
        raise query.error(total, index, UnexpectedRowCountStatementError(1, 1, 0))  #184 (line in Coconut source)
    try:  #185 (line in Coconut source)
        return query.stmt.decoder.run(resolve, answer)  #186 (line in Coconut source)
    except StatementProblem as problem:  #187 (line in Coconut source)
        raise query.error(total, index, problem.err) from problem  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #176 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #191 (line in Coconut source)

def _asked(state: State, ask: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #191 (line in Coconut source)
    try:  #192 (line in Coconut source)
        return ask()  #193 (line in Coconut source)
    except LibPQError as err:  #194 (line in Coconut source)
        raise _lost(  #195 (line in Coconut source)
            ServerConnectionError(serverError(err.diagnostics)) if err.diagnostics  #196 (line in Coconut source)
            else LocalConnectionError(str(err))  #197 (line in Coconut source)
            ) from err  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #191 (line in Coconut source)


def _check_connection(state: State, answer: _Answer) -> None:  #201 (line in Coconut source)
    """Whether the server closed the connection after an error."""  #202 (line in Coconut source)
    if state.conn.link is None:  #203 (line in Coconut source)
        raise _lost(ServerConnectionError(serverError(answer.diagnostics)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_connection)  #201 (line in Coconut source)


def run_script(state: State, sql: str) -> None:  #207 (line in Coconut source)
    """Run statements with semicolons between them, which have neither parameters nor results."""  #208 (line in Coconut source)
    answer = _asked(state, lambda: state.conn.ask(packet(b"Q", text(_query_text(sql)))))  #209 (line in Coconut source)
    if answer.failed:  #210 (line in Coconut source)
        _check_connection(state, answer)  #211 (line in Coconut source)
        raise _in_session(ScriptSessionError(sql, serverError(answer.diagnostics)))  #212 (line in Coconut source)
    if state.conn.copying is not None:  #213 (line in Coconut source)
        raise _lost(LocalConnectionError(  #214 (line in Coconut source)
            f"Unexpected result in script: Unexpected result status: {answer.status!r}"))  #215 (line in Coconut source)


# Types' numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_script)  #207 (line in Coconut source)


_TYPES_SQL = """
with
  inputs as (
    select * from unnest($1, $2) as x(schema_name, type_name)
  )
select null :: text, inputs.type_name, pg_type.oid :: int8, pg_type.typarray :: int8
from inputs
join pg_type on pg_type.oid = to_regtype(inputs.type_name)
where inputs.schema_name is null
union
select inputs.schema_name, inputs.type_name, pg_type.oid :: int8, pg_type.typarray :: int8
from inputs
join pg_namespace on pg_namespace.nspname = inputs.schema_name
join pg_type
  on pg_type.typname = inputs.type_name
  and pg_type.typnamespace = pg_namespace.oid
where inputs.schema_name is not null
"""  #239 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _texts(value: T.Any) -> Encoders.Params[T.Any]:  #242 (line in Coconut source)
    return _coconut_tail_call_of(Encoders.param)(Encoders.nonNullable(Encoders.foldableArray(value)))  #243 (line in Coconut source)


#: the numbers of types, from their schemas and names
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_texts)  #242 (line in Coconut source)


_select_types: Statement[T.Any, T.Any] = unpreparable(  #247 (line in Coconut source)
    _TYPES_SQL,  #248 (line in Coconut source)
    _texts(Encoders.nullable(Encoders.text)).__contramap__(_coconut.operator.itemgetter((0))).__mappend__(  #249 (line in Coconut source)
        _texts(Encoders.nonNullable(Encoders.text)).__contramap__(_coconut.operator.itemgetter((1)))),  #250 (line in Coconut source)
    Decoders.rowList(reduce(  #252 (line in Coconut source)
        lambda row, value: (  #253 (line in Coconut source)
            row.__fmap__(lambda before: lambda x: (*before, x)).__ap__(Decoders.column(value))), [  #254 (line in Coconut source)
            Decoders.nullable(Decoders.text),  #257 (line in Coconut source)
            Decoders.nonNullable(Decoders.text),  #258 (line in Coconut source)
            Decoders.nonNullable(Decoders.int8),  #259 (line in Coconut source)
            Decoders.nonNullable(Decoders.int8)],  #260 (line in Coconut source)
        T.cast(T.Any, Decoders.Row.__pure__(())))))  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #247 (line in Coconut source)


def _resolver(state: State, needs: frozenset[TypeName]) -> Resolver:  #267 (line in Coconut source)
    missing = [*(needs - state.types.keys()),]  #268 (line in Coconut source)
    if missing:  #269 (line in Coconut source)
        rows = run_statements(  #270 (line in Coconut source)
            state, [(_select_types, ([x for x, _ in missing], [x for _, x in missing])),]  #271 (line in Coconut source)
            )[0]  #272 (line in Coconut source)
        found = {  #273 (line in Coconut source)
            (schema, name): (oid, array_oid) for schema, name, oid, array_oid in rows}  #274 (line in Coconut source)
        unknown = frozenset(missing) - found.keys()  #276 (line in Coconut source)
        if unknown:  #277 (line in Coconut source)
            raise _in_session(MissingTypesSessionError(unknown))  #278 (line in Coconut source)
        state.types = frozendict({**state.types, **found})  # NOQA (a connection's state)  #279 (line in Coconut source)
    types = state.types  #280 (line in Coconut source)
    return types.__getitem__  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolver)  #267 (line in Coconut source)


__all__ = ["State", "UseProblem", "run_statements", "run_script"]  #284 (line in Coconut source)
