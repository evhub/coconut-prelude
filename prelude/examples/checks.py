#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5cbe3dfb

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/examples/checks.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Runs commands that check something, trying each again a few times if it
fails, and keeps their results in a database, to say what has changed since
the last time:

    python -m prelude.examples.checks checks.db "ping -c 1 localhost" "test -e /tmp"

It logs to stderr as it goes (a LoggingT over IO), and the results are rows
of the Check type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
import sys  #13 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #16 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #16 (line in Coconut source)
from prelude.base.classes import liftIO  #17 (line in Coconut source)
from prelude.Control.Monad.Logger import LoggingT  #18 (line in Coconut source)
from prelude.Control.Monad.Logger import logInfo  #18 (line in Coconut source)
from prelude.Control.Monad.Logger import logWarn  #18 (line in Coconut source)
from prelude.Control.Monad.Logger import runStderrLoggingT  #18 (line in Coconut source)
from prelude.Control.Retry import exponentialBackoff  #19 (line in Coconut source)
from prelude.Control.Retry import limitRetries  #19 (line in Coconut source)
from prelude.Control.Retry import retrying  #19 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #20 (line in Coconut source)
from prelude.Data.Time import UTCTime  #21 (line in Coconut source)
from prelude.Data.Time import getCurrentTime  #21 (line in Coconut source)
from prelude.Database.SQLite.Simple import Connection  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple import execute  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple import execute_  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple import query  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple import withConnection  #22 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #29 (line in Coconut source)
from prelude.System.Process.Typed import readProcessInterleaved  #30 (line in Coconut source)
from prelude.System.Process.Typed import shell  #30 (line in Coconut source)


class Check(_coconut.NamedTuple("Check", [("command", 'str'), ("passed", 'bool'), ("output", 'str'), ("at", 'UTCTime')])):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('command', 'passed', 'output', 'at')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        command: str  #33 (line in Coconut source)
        passed: bool  #33 (line in Coconut source)
        output: str  #33 (line in Coconut source)
        at: UTCTime  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (command, passed, output, at,) = _coconut.data_field_getters(4)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('command', 'passed', 'output', 'at'))  #33 (line in Coconut source)


#: three more times, after 50ms, 100ms, and 200ms
policy = (_coconut_op_U3c_U3e)(exponentialBackoff(50000), limitRetries(3))  #37 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def create(conn: Connection) -> IO[Unit]:  #42 (line in Coconut source)
    return _coconut_tail_call_of(execute_)(conn, """
    CREATE TABLE IF NOT EXISTS checks (command TEXT, passed INTEGER, output TEXT, at TEXT)
""")  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #42 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def latest(conn: Connection, command: str) -> IO[Maybe[Check]]:  #45 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #46 (line in Coconut source)
        listToMaybe,  #47 (line in Coconut source)
        query(Check, conn, "SELECT * FROM checks WHERE command = ? ORDER BY at DESC LIMIT 1", (command,)))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(latest)  #45 (line in Coconut source)


@do  #51 (line in Coconut source)
@_coconut_lazy_annotated  #52 (line in Coconut source)
async def attempt(command: str) -> LoggingT[IO, Check]:  #52 (line in Coconut source)
    code, output = await liftIO(readProcessInterleaved(shell(command)))  #53 (line in Coconut source)
    at = await liftIO(getCurrentTime)  #54 (line in Coconut source)
    await (pure(()) if code == ExitSuccess() else logWarn(f"{command}: {show(code)}"))  #55 (line in Coconut source)
    return pure(  #56 (line in Coconut source)
        Check(command, code == ExitSuccess(), output.decode(errors="replace"), at))  #57 (line in Coconut source)



@do  #61 (line in Coconut source)
@_coconut_lazy_annotated  #62 (line in Coconut source)
async def check(conn: Connection, command: str) -> LoggingT[IO, str]:  #62 (line in Coconut source)
    """Runs a command, and describes how it went."""  #63 (line in Coconut source)
    before = await liftIO(latest(conn, command))  #64 (line in Coconut source)
    now: Check = await retrying(  #65 (line in Coconut source)
        policy, lambda _, result: pure(not result.passed), lambda _: attempt(command))  #66 (line in Coconut source)
    await liftIO(execute(conn, "INSERT INTO checks VALUES (?, ?, ?, ?)", now))  #68 (line in Coconut source)
    await logInfo(f"{command}: done")  #69 (line in Coconut source)
    return pure(f"{'ok  ' if now.passed else 'FAIL'} {command}{changed(before, now)}")  #70 (line in Coconut source)



if TYPE_CHECKING:  #73 (line in Coconut source)
    def changed(before: Maybe[Check], now: Check) -> str:  #73 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut.isinstance(before, Just):  #75 (line in Coconut source)
            _coconut_case_before_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(before))[0]  #75 (line in Coconut source)
            if _coconut_case_before_0.passed != now.passed:  #75 (line in Coconut source)
                return (f" ({'fixed' if now.passed else 'broken'} since {show(_coconut_case_before_0.at)})")  #76 (line in Coconut source)
        return ""  #78 (line in Coconut source)


else:  #73 (line in Coconut source)
    @_coconut_match_params('1 before, now', {"before": 'Maybe[Check]', "now": 'Check', "return": 'str'})  #73 (line in Coconut source)
    def changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("now" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("now")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #75 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_1  #75 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_before = _coconut_match_temp_2[0]  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                before = _coconut_match_set_name_before  #75 (line in Coconut source)
                now = _coconut_match_set_name_now  #75 (line in Coconut source)
                if before.passed != now.passed:  #75 (line in Coconut source)

                    return (f" ({'fixed' if now.passed else 'broken'} since {show(before.at)})")  #76 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_0 = False  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2:  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)

                return ""  #78 (line in Coconut source)



        if not _coconut_match_check_0:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def changed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #73 (line in Coconut source)




@_coconut_tco  #81 (line in Coconut source)
def main(path: str, commands: T.List[str]) -> IO[Unit]:  #81 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3e_U3e_U3d))(withConnection(path, lambda conn: (_coconut_op_U3e_U3e_U3e)(create(conn), runStderrLoggingT(mapM(_coconut_partial(check, conn), commands)))), _coconut_partial(mapM_,  #82 (line in Coconut source)
        putStrLn))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(main)  #81 (line in Coconut source)


if __name__ == "__main__":  #87 (line in Coconut source)
    unIO(main(sys.argv[1], sys.argv[2:]))  #88 (line in Coconut source)
