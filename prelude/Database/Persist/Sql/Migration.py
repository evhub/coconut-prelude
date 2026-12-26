#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7b2c259

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Persist/Sql/Migration.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Sql.Migration: making the tables of a database be those of
the entities, which adds, changes, and removes columns. What could lose data
needs runMigrationUnsafe.

    runMigration(migrateModels([Person, BlogPost]))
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import lift  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import putStr  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.Control.Exception import throwIO  #15 (line in Coconut source)
from prelude.Control.Monad import mapM_  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import execWriterT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import tell  #17 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import rawExecute  #18 (line in Coconut source)
from prelude.Database.Persist.Sql.Raw import withBackend  #18 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import CautiousMigration  #19 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import SqlPersistT  #19 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #20 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #21 (line in Coconut source)
from prelude.System.IO import stderr  #21 (line in Coconut source)


#: type Migration = WriterT [Text] (WriterT CautiousMigration (ReaderT SqlBackend IO)) ()
#: -- statements to run, or errors that say why there aren't any
if TYPE_CHECKING:  #26 (line in Coconut source)
    Migration = _coconut.TypeAliasType("Migration", 'WriterT[T.List[str], WriterT, Unit]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    Migration = _coconut_type_alias('Migration', 'WriterT[T.List[str], WriterT, Unit]', _coconut.globals())  #26 (line in Coconut source)



class PersistUnsafeMigrationException(Exception):  #29 (line in Coconut source)
    """
    newtype PersistUnsafeMigrationException = PersistUnsafeMigrationException [(Bool, Sql)]
    -- a migration that runMigration won't run, since some of it could lose data
    """  #33 (line in Coconut source)

    def __init__(self, migration: CautiousMigration):  #35 (line in Coconut source)
        super().__init__(migration)  #36 (line in Coconut source)
        self.migration = migration  # NOQA (an exception's fields)  #37 (line in Coconut source)


    def __str__(self) -> str:  #39 (line in Coconut source)
        return ("\n\nDatabase migration: manual intervention required.\n"  #40 (line in Coconut source)
            + "The unsafe actions are prefixed by '***' below:\n\n"  #41 (line in Coconut source)
            + "".join(  #42 (line in Coconut source)
                (f"{'*** ' if unsafe else '    '}{sql};\n" for unsafe, sql in self.migration)))  #43 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #39 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #39 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def migrate(entity: type) -> Migration:  #48 (line in Coconut source)
    """
    migrate :: [EntityDef] -> EntityDef -> Migration
    -- what makes an entity's table be as its type is now
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(_in_database(withBackend(lambda conn: conn.connMigrateSql(entityDef(entity)))).__bind__)(  #53 (line in Coconut source)
        addMigrations)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrate)  #48 (line in Coconut source)


def _in_database(  #58 (line in Coconut source)
    action: SqlPersistT[T.Any]  #59 (line in Coconut source)
    ) -> WriterT[T.List[str], WriterT, T.Any]:  #60 (line in Coconut source)
    return T.cast(T.Any, WriterT).__lift__(  #60 (line in Coconut source)
        lift(action))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_database)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def migrateModels(entities: _coconut.typing.Sequence[type]) -> Migration:  #65 (line in Coconut source)
    """
    migrateModels :: [EntityDef] -> Migration
    -- of several entities, with those that others refer to first
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(migrate, list(entities))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migrateModels)  #65 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def reportError(err: str) -> Migration:  #73 (line in Coconut source)
    """
    reportError :: Text -> Migration
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(reportErrors)([err,])  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportError)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def reportErrors(errs: T.List[str]) -> Migration:  #80 (line in Coconut source)
    """
    reportErrors :: [Text] -> Migration
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(tell)(errs)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportErrors)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def addMigration(unsafe: bool, sql: str) -> Migration:  #87 (line in Coconut source)
    """
    addMigration :: Bool -> Sql -> Migration
    -- a statement of your own, and whether it could lose data
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(addMigrations)([(unsafe, sql),])  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMigration)  #87 (line in Coconut source)


def addMigrations(statements: CautiousMigration) -> Migration:  #95 (line in Coconut source)
    """
    addMigrations :: CautiousMigration -> Migration
    """  #98 (line in Coconut source)
    return T.cast(T.Any, WriterT).__lift__(tell(statements))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMigrations)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def runSqlCommand(action: SqlPersistT[Unit]) -> Migration:  #102 (line in Coconut source)
    """
    runSqlCommand :: SqlPersistT IO () -> Migration
    -- does something to the database while the migration is being worked out
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_in_database)(action)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqlCommand)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def parseMigration(  #110 (line in Coconut source)
    migration: Migration  #111 (line in Coconut source)
    ) -> SqlPersistT[Either[T.List[str], CautiousMigration]]:  #112 (line in Coconut source)
    """
    parseMigration :: MonadIO m => Migration -> ReaderT SqlBackend m (Either [Text] CautiousMigration)
    -- what it would do, or the errors
    """  #116 (line in Coconut source)
    if TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_lambda_0 = (  #118 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #117 (line in Coconut source)
            Left(errs) if errs else Right(statements))) for  #118 (line in Coconut source)
            [errs, statements] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #117 (line in Coconut source)
    else:  #117 (line in Coconut source)
        @_coconut_tco  #117 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #117 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_set_name_errs = _coconut_sentinel  #117 (line in Coconut source)
                _coconut_match_set_name_statements = _coconut_sentinel  #117 (line in Coconut source)
                errs = _coconut_sentinel  #117 (line in Coconut source)
                statements = _coconut_sentinel  #117 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((errs, statements))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #117 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((errs, statements))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
            _coconut_match_set_name_errs = _coconut_match_temp_0[0]  #117 (line in Coconut source)
            _coconut_match_set_name_statements = _coconut_match_temp_0[1]  #117 (line in Coconut source)
            if _coconut_match_kwargs:  #117 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((errs, statements))', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)
            errs = _coconut_match_set_name_errs  #117 (line in Coconut source)
            statements = _coconut_match_set_name_statements  #117 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #117 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((errs, statements))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)
            if errs:  #118 (line in Coconut source)
                return _coconut_tail_call_of(Left)(errs)  #118 (line in Coconut source)
            return _coconut_tail_call_of(Right)(statements)  #118 (line in Coconut source)

    return _coconut_tail_call_of(_in_reader(runWriterT(execWriterT(migration))).__fmap__)(((lambda _coconut_lambda_arg_0: ([((  #117 (line in Coconut source)
        Left(errs) if errs else Right(statements))) for  #118 (line in Coconut source)
        [errs, statements] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMigration)  #110 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _in_reader(m: T.Any) -> SqlPersistT[T.Any]:  #122 (line in Coconut source)
    from prelude.Control.Monad.Trans.Reader import asReaderT  #123 (line in Coconut source)
    return _coconut_tail_call_of(asReaderT)(m)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_reader)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _statements(migration: Migration) -> SqlPersistT[CautiousMigration]:  #127 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _ = result = statements = _coconut.typing.cast(_coconut.typing.Any, None)  #128 (line in Coconut source)
        else:  #128 (line in Coconut source)
            try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #128 (line in Coconut source)
            except _coconut.NameError: pass  #128 (line in Coconut source)
            try: result = _coconut_lambda_locals_0['result'] if 'result' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #128 (line in Coconut source)
            except _coconut.NameError: pass  #128 (line in Coconut source)
            try: statements = _coconut_lambda_locals_0['statements'] if 'statements' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #128 (line in Coconut source)
            except _coconut.NameError: pass  #128 (line in Coconut source)
        if TYPE_CHECKING:  #128 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(not sql.startswith("CREATe ")) for [_coconut_wildcard, sql] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #133 (line in Coconut source)
        else:  #128 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #128 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
                if TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_match_set_name_sql = _coconut_sentinel  #128 (line in Coconut source)
                    sql = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #128 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, sql))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #128 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #128 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, sql))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                _coconut_match_set_name_sql = _coconut_match_temp_1[1]  #128 (line in Coconut source)
                if _coconut_match_kwargs:  #128 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, sql))', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #128 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #128 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, sql))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)
                return not sql.startswith("CREATe ")  #133 (line in Coconut source)

        return _coconut_lambda_1  #128 (line in Coconut source)
    return _coconut_tail_call_of(parseMigration(migration).__bind__)(lambda result: withBackend(lambda _: either(  #128 (line in Coconut source)
        lambda errs: throwIO(ValueError("\n".join(errs))),  #129 (line in Coconut source)
        # (as in Haskell, a table that's made is before what refers to it, if
        #  its statement starts with this and not with CREATE)
        lambda statements: IO.__pure__(sorted(  #132 (line in Coconut source)
            statements, key=(((lambda _coconut_lambda_arg_0: ([(not sql.startswith("CREATe ")) for [_coconut_wildcard, sql] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: _, lambda: result, lambda: statements, ))))))), result)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_statements)  #127 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def getMigration(migration: Migration) -> SqlPersistT[T.List[str]]:  #139 (line in Coconut source)
    """
    getMigration :: MonadIO m => Migration -> ReaderT SqlBackend m [Sql]
    -- the statements that it would run
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_statements(migration).__fmap__)(lambda statements: [sql for _, sql in statements])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMigration)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def showMigration(migration: Migration) -> SqlPersistT[T.List[str]]:  #147 (line in Coconut source)
    """
    showMigration :: MonadIO m => Migration -> ReaderT SqlBackend m [Text]
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(getMigration(migration).__fmap__)(lambda statements: [sql + ";" for sql in statements])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showMigration)  #147 (line in Coconut source)


@do  #154 (line in Coconut source)
async def printMigration(migration: Migration) -> SqlPersistT[Unit]:  #155 (line in Coconut source)
    """
    printMigration :: MonadIO m => Migration -> ReaderT SqlBackend m ()
    """  #158 (line in Coconut source)
    statements = await showMigration(migration)  #159 (line in Coconut source)
    return withBackend(lambda _: putStr("".join((sql + "\n" for sql in statements))))  #160 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(printMigration)  #154 (line in Coconut source)


@do  #163 (line in Coconut source)
async def _run(  #164 (line in Coconut source)
    migration: Migration,  #165 (line in Coconut source)
    unsafe: bool,  #166 (line in Coconut source)
    quiet: bool  #167 (line in Coconut source)
    ) -> SqlPersistT[T.List[str]]:  #168 (line in Coconut source)
    found = await _statements(migration)  #169 (line in Coconut source)
    if not unsafe and any((is_unsafe for is_unsafe, _ in found)):  #170 (line in Coconut source)
        return withBackend(lambda _: throwIO(PersistUnsafeMigrationException(found)))  #171 (line in Coconut source)
    statements = [sql for _, sql in found]  #172 (line in Coconut source)
    await mapM_((lambda sql: _migrate_one(sql, quiet)), statements)  #173 (line in Coconut source)
    return withBackend(lambda _: IO.__pure__(statements))  #174 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #163 (line in Coconut source)


@do  #177 (line in Coconut source)
async def _migrate_one(sql: str, quiet: bool) -> SqlPersistT[Unit]:  #178 (line in Coconut source)
    if not quiet:  #179 (line in Coconut source)
        await withBackend(lambda _: hPutStrLn(stderr, "Migrating: " + sql))  #180 (line in Coconut source)
    return rawExecute(sql, [])  #181 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_migrate_one)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def runMigration(migration: Migration) -> SqlPersistT[Unit]:  #184 (line in Coconut source)
    """
    runMigration :: MonadIO m => Migration -> ReaderT SqlBackend m ()
    -- says what it does on stderr. If any of it could lose data, it's a
    --  PersistUnsafeMigrationException instead, and nothing is done
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_run(migration, False, False).__fmap__)(const(()))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMigration)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def runMigrationQuiet(migration: Migration) -> SqlPersistT[T.List[str]]:  #193 (line in Coconut source)
    """
    runMigrationQuiet :: MonadIO m => Migration -> ReaderT SqlBackend m [Text]
    -- gives the statements, rather than writing them
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_run)(migration, False, True)  #198 (line in Coconut source)


#: runMigrationSilent :: MonadUnliftIO m => Migration -> ReaderT SqlBackend m [Text]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMigrationQuiet)  #193 (line in Coconut source)


runMigrationSilent = runMigrationQuiet  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def runMigrationUnsafe(migration: Migration) -> SqlPersistT[Unit]:  #205 (line in Coconut source)
    """
    runMigrationUnsafe :: MonadIO m => Migration -> ReaderT SqlBackend m ()
    -- even if it loses data
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_run(migration, True, False).__fmap__)(const(()))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMigrationUnsafe)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def runMigrationUnsafeQuiet(migration: Migration) -> SqlPersistT[T.List[str]]:  #213 (line in Coconut source)
    """
    runMigrationUnsafeQuiet :: MonadIO m => Migration -> ReaderT SqlBackend m [Text]
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_run)(migration, True, True)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMigrationUnsafeQuiet)  #213 (line in Coconut source)


__all__ = [  #220 (line in Coconut source)
    "PersistUnsafeMigrationException",  #221 (line in Coconut source)
    "migrate",  #222 (line in Coconut source)
    "migrateModels",  #223 (line in Coconut source)
    "reportError",  #224 (line in Coconut source)
    "reportErrors",  #225 (line in Coconut source)
    "addMigration",  #226 (line in Coconut source)
    "addMigrations",  #227 (line in Coconut source)
    "runSqlCommand",  #228 (line in Coconut source)
    "parseMigration",  #229 (line in Coconut source)
    "getMigration",  #230 (line in Coconut source)
    "showMigration",  #231 (line in Coconut source)
    "printMigration",  #232 (line in Coconut source)
    "runMigration",  #233 (line in Coconut source)
    "runMigrationQuiet",  #234 (line in Coconut source)
    "runMigrationSilent",  #235 (line in Coconut source)
    "runMigrationUnsafe",  #236 (line in Coconut source)
    "runMigrationUnsafeQuiet",  #237 (line in Coconut source)
    "Migration"]  #238 (line in Coconut source)
