#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14286409

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Hasql/Transaction/Sessions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Transaction.Sessions: running transactions.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #10 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #11 (line in Coconut source)
from prelude.Hasql import Decoders  #12 (line in Coconut source)
from prelude.Hasql import Encoders  #12 (line in Coconut source)
from prelude.Hasql.Errors import ScriptSessionError  #13 (line in Coconut source)
from prelude.Hasql.Errors import ServerStatementError  #13 (line in Coconut source)
from prelude.Hasql.Errors import SessionError  #13 (line in Coconut source)
from prelude.Hasql.Errors import StatementSessionError  #13 (line in Coconut source)
from prelude.Hasql.Session import Session  #16 (line in Coconut source)
from prelude.Hasql.Session import statement  #16 (line in Coconut source)
from prelude.Hasql.Statement import Statement  #17 (line in Coconut source)
from prelude.Hasql.Statement import preparable  #17 (line in Coconut source)
from prelude.Hasql.Transaction import Transaction  #18 (line in Coconut source)
from prelude.Hasql.Transaction.Config import IsolationLevel  #19 (line in Coconut source)
from prelude.Hasql.Transaction.Config import Mode  #19 (line in Coconut source)
from prelude.Hasql.Transaction.Config import Read_  #19 (line in Coconut source)
from prelude.Hasql.Transaction.Config import ReadCommitted  #19 (line in Coconut source)
from prelude.Hasql.Transaction.Config import RepeatableRead  #19 (line in Coconut source)
from prelude.Hasql.Transaction.Config import Serializable  #19 (line in Coconut source)
from prelude.Hasql.Transaction.Config import Write  #19 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _command(sql: str) -> Session[Unit]:  #30 (line in Coconut source)
    return _coconut_tail_call_of(statement)((), T.cast(Statement[Unit, Unit], preparable(  #31 (line in Coconut source)
        sql, Encoders.noParams, Decoders.noResult)))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command)  #30 (line in Coconut source)


_LEVELS: T.Mapping[IsolationLevel, str] = _coconut_frozendict({ReadCommitted(): "READ COMMITTED",  #36 (line in Coconut source)
    RepeatableRead(): "REPEATABLE READ",  #38 (line in Coconut source)
    Serializable(): "SERIALIZABLE"})  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

_MODES: T.Mapping[Mode, str] = _coconut_frozendict({Read_(): "READ ONLY", Write(): "READ WRITE"})  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

#: conflicts with other transactions: serialization failures and deadlocks
_CONFLICTS = ("40001", "40P01")  #45 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    def _is_conflict(err: SessionError) -> bool:  #48 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, StatementSessionError, 'StatementSessionError', 6)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ServerStatementError, 'ServerStatementError', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ScriptSessionError, 'ScriptSessionError', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        if _coconut.isinstance(err, StatementSessionError) and _coconut.bool():  #50 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(StatementSessionError)(err))[5]  #50 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ServerStatementError)  #50 (line in Coconut source)
            _coconut_case_err_0 = _coconut.data_fields_tuple(_coconut.fields_of(ServerStatementError)(_coconut_case_item_0))[0]  #50 (line in Coconut source)
            return (_coconut_case_err_0.code in _CONFLICTS)  #51 (line in Coconut source)
        if _coconut.isinstance(err, ScriptSessionError):  #53 (line in Coconut source)
            _coconut_case_err_1 = _coconut.data_fields_tuple(_coconut.fields_of(ScriptSessionError)(err))[1]  #53 (line in Coconut source)
            return _coconut_case_err_1.code in _CONFLICTS  #53 (line in Coconut source)
        return False  #54 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_match_params('1 err', {"err": 'SessionError', "return": 'bool'})  #48 (line in Coconut source)
    def _is_conflict(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StatementSessionError if TYPE_CHECKING or _coconut_type(StatementSessionError) is _coconut_type else _coconut_checkable(StatementSessionError)):  #50 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, StatementSessionError, 'StatementSessionError', 6)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[5]  #50 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, ServerStatementError if TYPE_CHECKING or _coconut_type(ServerStatementError) is _coconut_type else _coconut_checkable(ServerStatementError)):  #50 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ServerStatementError, 'ServerStatementError', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #50 (line in Coconut source)
                                _coconut_match_set_name_err = _coconut_match_temp_3[0]  #50 (line in Coconut source)
                                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                    _coconut_match_check_0 = True  #50 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #50 (line in Coconut source)
                                _coconut_match_check_0 = None  #50 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, ServerStatementError, 'ServerStatementError', 1, ())  #50 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #50 (line in Coconut source)
                        _coconut_match_check_0 = None  #50 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, StatementSessionError, 'StatementSessionError', 6, ())  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                err = _coconut_match_set_name_err  #50 (line in Coconut source)

                return (err.code in _CONFLICTS)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ScriptSessionError if TYPE_CHECKING or _coconut_type(ScriptSessionError) is _coconut_type else _coconut_checkable(ScriptSessionError)):  #53 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ScriptSessionError, 'ScriptSessionError', 2)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_5[1]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, ScriptSessionError, 'ScriptSessionError', 2, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                err = _coconut_match_set_name_err  #53 (line in Coconut source)

                return err.code in _CONFLICTS  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)

                return False  #54 (line in Coconut source)



        if not _coconut_match_check_0:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_conflict', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #48 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #58 (line in Coconut source)

@do  #57 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
async def _attempt(  #58 (line in Coconut source)
    begin: str,  #59 (line in Coconut source)
    retries: bool,  #60 (line in Coconut source)
    body: Transaction[_coconut_typevar_A_0]  #61 (line in Coconut source)
    ) -> Session[Maybe[_coconut_typevar_A_0]]:  #62 (line in Coconut source)
    """The result, or Nothing if it has to be tried again."""  #63 (line in Coconut source)
    await _command(begin)  #64 (line in Coconut source)
    done: Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_0, bool])] = await catchError(  #65 (line in Coconut source)
        runStateT(Transaction.resolve(body).unTransaction, True).__fmap__(Just),  #66 (line in Coconut source)
        lambda err: _command("ABORT").__bind__(lambda _: _handled(err, retries)))  #67 (line in Coconut source)
    if not (isinstance)(done, Just):  #69 (line in Coconut source)
        return pure(nothing)  #70 (line in Coconut source)
    result, commits = done.x  #71 (line in Coconut source)
    return catchError(  #72 (line in Coconut source)
        _command("COMMIT" if commits else "ABORT").__fmap__(lambda _: Just(result)),  #73 (line in Coconut source)
        _coconut_complex_partial(_handled, {1: retries}, 2, ()))  #74 (line in Coconut source)



@_coconut_tco  #78 (line in Coconut source)
def _handled(err: SessionError, retries: bool) -> Session[T.Any]:  #78 (line in Coconut source)
    if retries and _is_conflict(err):  #79 (line in Coconut source)
        return _coconut_tail_call_of(pure)(nothing)  #79 (line in Coconut source)
    return _coconut_tail_call_of(throwError)(err)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled)  #78 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def _run(  #82 (line in Coconut source)
    retries: bool,  #83 (line in Coconut source)
    level: IsolationLevel,  #84 (line in Coconut source)
    mode: Mode,  #85 (line in Coconut source)
    body: Transaction[_coconut_typevar_A_1]  #86 (line in Coconut source)
    ) -> Session[_coconut_typevar_A_1]:  #87 (line in Coconut source)
    return _coconut_tail_call_of(_attempt(f"BEGIN ISOLATION LEVEL {_LEVELS[level]} {_MODES[mode]}", retries, body).__bind__)(  #88 (line in Coconut source)
        lambda found: pure(found.x) if (isinstance)(found, Just) else _run(  #89 (line in Coconut source)
            retries, level, mode, body))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #82 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def transaction(  #95 (line in Coconut source)
    level: IsolationLevel,  #96 (line in Coconut source)
    mode: Mode,  #97 (line in Coconut source)
    body: Transaction[_coconut_typevar_A_2]  #98 (line in Coconut source)
    ) -> Session[_coconut_typevar_A_2]:  #99 (line in Coconut source)
    """
    transaction :: IsolationLevel -> Mode -> Transaction a -> Session a
    -- again and again, as long as it's in conflict with others
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_run)(True, level, mode, body)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transaction)  #95 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def transactionNoRetry(  #107 (line in Coconut source)
    level: IsolationLevel,  #108 (line in Coconut source)
    mode: Mode,  #109 (line in Coconut source)
    body: Transaction[_coconut_typevar_A_3]  #110 (line in Coconut source)
    ) -> Session[_coconut_typevar_A_3]:  #111 (line in Coconut source)
    """
    transactionNoRetry :: IsolationLevel -> Mode -> Transaction a -> Session a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_run)(False, level, mode, body)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transactionNoRetry)  #107 (line in Coconut source)


__all__ = [  #118 (line in Coconut source)
    "transaction",  #119 (line in Coconut source)
    "transactionNoRetry",  #120 (line in Coconut source)
    "Mode",  #121 (line in Coconut source)
    "Read_",  #122 (line in Coconut source)
    "Write",  #123 (line in Coconut source)
    "IsolationLevel",  #124 (line in Coconut source)
    "ReadCommitted",  #125 (line in Coconut source)
    "RepeatableRead",  #126 (line in Coconut source)
    "Serializable"]  #127 (line in Coconut source)
