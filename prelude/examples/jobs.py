#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa1391202

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/jobs.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A job runner, as an application over ReaderT: its workers share a log and a
counter through the environment, each job has a time limit, and one that fails
doesn't stop the others. UnliftIO's functions take the application's actions
directly, with no lifting.

    python -m prelude.examples.jobs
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




from prelude import IO  #11 (line in Coconut source)
from prelude import Unit  #11 (line in Coconut source)
from prelude import Maybe  #11 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import Nothing  #11 (line in Coconut source)
from prelude import Either  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import do  #11 (line in Coconut source)
from prelude import mapM_  #11 (line in Coconut source)
from prelude import pure  #11 (line in Coconut source)
from prelude import putStrLn  #11 (line in Coconut source)
from prelude import show  #11 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #26 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #27 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #28 (line in Coconut source)
from prelude.UnliftIO import MVar  #29 (line in Coconut source)
from prelude.UnliftIO import TVar  #29 (line in Coconut source)
from prelude.UnliftIO import atomically  #29 (line in Coconut source)
from prelude.UnliftIO import modifyMVar_  #29 (line in Coconut source)
from prelude.UnliftIO import modifyTVar_  #29 (line in Coconut source)
from prelude.UnliftIO import newMVar  #29 (line in Coconut source)
from prelude.UnliftIO import newTVarIO  #29 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrentlyN  #29 (line in Coconut source)
from prelude.UnliftIO import readMVar  #29 (line in Coconut source)
from prelude.UnliftIO import readTVarIO  #29 (line in Coconut source)
from prelude.UnliftIO import throwIO  #29 (line in Coconut source)
from prelude.UnliftIO import timeout  #29 (line in Coconut source)
from prelude.UnliftIO import tryAny  #29 (line in Coconut source)
from prelude.UnliftIO.Concurrent import threadDelay  #41 (line in Coconut source)


class Job(_coconut.NamedTuple("Job", [("name", 'str'), ("millis", 'int'), ("fails", 'bool')])):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('name', 'millis', 'fails')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        name: str  #44 (line in Coconut source)
        millis: int  #44 (line in Coconut source)
        fails: bool  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, millis, fails,) = _coconut.data_field_getters(3)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    def __new__(cls, name: str, millis: int, fails: bool=False):  #44 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, millis, fails))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #44 (line in Coconut source)
        _field_defaults = {"fails": __new__.__defaults__[0]}  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'millis', 'fails'))  #44 (line in Coconut source)


class Env(_coconut.NamedTuple("Env", [("log", 'MVar'), ("finished", 'TVar'), ("prefix", 'str')])):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('log', 'finished', 'prefix')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        log: MVar  #47 (line in Coconut source)
        finished: TVar  #47 (line in Coconut source)
        prefix: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (log, finished, prefix,) = _coconut.data_field_getters(3)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('log', 'finished', 'prefix'))  #47 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    App = _coconut.TypeAliasType("App", 'ReaderT[Env, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    App = _coconut_type_alias('App', 'ReaderT[Env, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #50 (line in Coconut source)



@do  #53 (line in Coconut source)
@_coconut_lazy_annotated  #54 (line in Coconut source)
async def say(message: str) -> App[Unit]:  #54 (line in Coconut source)
    """Adds a line to the log."""  #55 (line in Coconut source)
    env = await ask  #56 (line in Coconut source)
    return modifyMVar_(env.log, lambda messages: pure([*messages, env.prefix + message]))  #57 (line in Coconut source)



@do  #60 (line in Coconut source)
@_coconut_lazy_annotated  #61 (line in Coconut source)
async def run_job(job: Job) -> App[int]:  #61 (line in Coconut source)
    """Runs a job, for how long it took."""  #62 (line in Coconut source)
    await say("started")  #63 (line in Coconut source)
    await threadDelay(job.millis * 1000)  #64 (line in Coconut source)
    if job.fails:  #65 (line in Coconut source)
        await throwIO(ValueError(f"{job.name} went wrong"))  #66 (line in Coconut source)
    env = await ask  #67 (line in Coconut source)
    await atomically(modifyTVar_(env.finished, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #68 (line in Coconut source)
    return pure(job.millis)  #69 (line in Coconut source)



@do  #72 (line in Coconut source)
@_coconut_lazy_annotated  #73 (line in Coconut source)
async def report(limit: int, job: Job) -> App[str]:  #73 (line in Coconut source)
    """Runs a job for at most limit milliseconds, and says how it went."""  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def _coconut_lambda_0(env: Env):  #75 (line in Coconut source)
        return _coconut_tail_call_of(Env)(env.log, env.finished, f"{job.name}: ")  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Env": lambda: Env})  #75 (line in Coconut source)



    in_job = _coconut_lambda_0  #75 (line in Coconut source)
    result: Maybe[Either[Exception, int]] = await timeout(  #76 (line in Coconut source)
        limit * 1000, tryAny(local(in_job, run_job(job))))  #77 (line in Coconut source)
    _coconut_case_match_to_0 = result  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #80 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #80 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #80 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #80 (line in Coconut source)
            _coconut_case_match_check_0 = True  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
        return pure(f"{job.name} ran out of time")  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #82 (line in Coconut source)
        if not TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #82 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #82 (line in Coconut source)
                _coconut_match_set_name_e = _coconut.unmatched  #82 (line in Coconut source)
                e = _coconut.unmatched  #82 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #82 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[0]  #82 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #82 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_3[0]  #82 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0:  #82 (line in Coconut source)
                e = _coconut_match_set_name_e  #82 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
            return pure(f"{job.name} failed: {e}")  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
                _coconut_match_set_name_millis = _coconut.unmatched  #84 (line in Coconut source)
                millis = _coconut.unmatched  #84 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #84 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #84 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #84 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #84 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_millis = _coconut_match_temp_6[0]  #84 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_case_match_check_0:  #84 (line in Coconut source)
                millis = _coconut_match_set_name_millis  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            return pure(f"{job.name} took {millis} ms")  #85 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #79 (line in Coconut source)
                _coconut.match_already_handled()  #79 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #79 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #79 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #79 (line in Coconut source)
                    _coconut.match_already_handled()  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #79 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #79 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #79 (line in Coconut source)
            assert not _coconut.isinstance(result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #79 (line in Coconut source)


@do  #88 (line in Coconut source)
@_coconut_lazy_annotated  #89 (line in Coconut source)
async def run_all(jobs: _coconut.typing.Sequence[Job], limit: int=200) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[str], int])]:  #89 (line in Coconut source)
    """Runs jobs, three at a time, for their reports, the log, and how many finished."""  #90 (line in Coconut source)
    env = Env(await newMVar([]), await newTVarIO(0), "")  #91 (line in Coconut source)
    reports: _coconut.typing.Sequence[str] = await runReaderT(  #92 (line in Coconut source)
        pooledForConcurrentlyN(3, jobs, _coconut_partial(report, limit)), env)  #93 (line in Coconut source)
    log: _coconut.typing.Sequence[str] = await readMVar(env.log)  #95 (line in Coconut source)
    finished: int = await readTVarIO(env.finished)  #96 (line in Coconut source)
    return pure((reports, log, finished))  #97 (line in Coconut source)



@do  #100 (line in Coconut source)
@_coconut_lazy_annotated  #101 (line in Coconut source)
async def main() -> IO[Unit]:  #101 (line in Coconut source)
    reports, _, finished = await run_all([  #102 (line in Coconut source)
        Job("backup", 20),  #103 (line in Coconut source)
        Job("import", 5000),  #104 (line in Coconut source)
        Job("email", 5, fails=True),  #105 (line in Coconut source)
        Job("cleanup", 10)])  #106 (line in Coconut source)
    await mapM_(putStrLn, reports)  #108 (line in Coconut source)
    return putStrLn("finished: " + show(finished))  #109 (line in Coconut source)



if __name__ == "__main__":  #112 (line in Coconut source)
    unsafePerformIO(main())  #113 (line in Coconut source)


__all__ = [  #116 (line in Coconut source)
    "Job",  #117 (line in Coconut source)
    "Env",  #118 (line in Coconut source)
    "App",  #119 (line in Coconut source)
    "say",  #120 (line in Coconut source)
    "run_job",  #121 (line in Coconut source)
    "report",  #122 (line in Coconut source)
    "run_all",  #123 (line in Coconut source)
    "main"]  #124 (line in Coconut source)
