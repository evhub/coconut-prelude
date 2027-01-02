#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7e3f2d81

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/System/Cron/Schedule.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Cron.Schedule (from the cron package): running things on a schedule, in
this program.

    @do
    async def jobs() -> Schedule[Unit]:
        await addJob(putStrLn("another minute"), "* * * * *")
        return addJob(putStrLn("a new day"), "@daily")

    unsafePerformIO(execSchedule(jobs()))

Each job is a thread that waits for the next minute, in UTC, and starts the
action in another thread if it's one of the schedule's. They only last as long
as the program does.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.io import print  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #23 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #23 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #23 (line in Coconut source)
from prelude.Control.Monad import forever  #24 (line in Coconut source)
from prelude.Control.Monad import mapM  #24 (line in Coconut source)
from prelude.Control.Monad import void  #24 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import parseOnly  #27 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #28 (line in Coconut source)
from prelude.System.Cron.Internal.Check import scheduleMatches  #29 (line in Coconut source)
from prelude.System.Cron.Internal.Schedule import findNextMinuteDelay  #30 (line in Coconut source)
from prelude.System.Cron.Parser import cronSchedule  #31 (line in Coconut source)
from prelude.System.Cron.Types import CronSchedule  #32 (line in Coconut source)


class Job(_coconut.NamedTuple("Job", [("schedule", 'CronSchedule'), ("action", 'IO[T.Any]')])):  #35 (line in Coconut source)
    """data Job = Job CronSchedule (IO ())"""  #36 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('schedule', 'action')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        schedule: CronSchedule  #35 (line in Coconut source)
        action: IO[T.Any]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schedule, action,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

    def __show__(self) -> str:  #37 (line in Coconut source)
        return f"(Job {self.schedule.__show__()})"  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schedule', 'action'))  #37 (line in Coconut source)

class ParseError(_coconut.NamedTuple("ParseError", [("message", 'str')])):  #40 (line in Coconut source)
    """newtype ScheduleError = ParseError String"""  #41 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('message',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        message: str  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #40 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    ScheduleError = _coconut.TypeAliasType("ScheduleError", 'ParseError')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    ScheduleError = _coconut_type_alias('ScheduleError', 'ParseError', _coconut.globals())  #44 (line in Coconut source)


#: newtype ScheduleT m a = ScheduleT {unSchedule :: StateT [Job] (ExceptT ScheduleError m) a}
#: -- which is just that StateT here
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    ScheduleT = _coconut.TypeAliasType("ScheduleT", 'StateT[T.List[Job], ExceptT[ParseError, _coconut_typevar_M_0, T.Any], _coconut_typevar_A_0]', type_params=(_coconut_typevar_M_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    ScheduleT = _coconut_type_alias('ScheduleT', 'StateT[T.List[Job], ExceptT[ParseError, _coconut_typevar_M_0, T.Any], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_M_0, _coconut_typevar_A_0,))  #48 (line in Coconut source)


#: type Schedule = ScheduleT Identity
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    Schedule = _coconut.TypeAliasType("Schedule", 'StateT[T.List[Job], T.Any, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    Schedule = _coconut_type_alias('Schedule', 'StateT[T.List[Job], T.Any, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #51 (line in Coconut source)



if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def addJob(action: IO[T.Any], schedule: str) -> StateT[T.List[Job], T.Any, Unit]:  #54 (line in Coconut source)
        """
    addJob :: MonadSchedule m => IO () -> Text -> m ()
    -- runs an action on a schedule, which is written as in a crontab
    """  #54 (line in Coconut source)

        _coconut_case_match_to_0 = parseOnly(cronSchedule, schedule)  #58 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #61 (line in Coconut source)
            _coconut_match_set_name_parsed = _coconut.unmatched  #61 (line in Coconut source)
            parsed = _coconut.unmatched  #61 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #61 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #61 (line in Coconut source)
                _coconut_match_set_name_parsed = _coconut_match_temp_0[0]  #61 (line in Coconut source)
                _coconut_case_match_check_0 = True  #61 (line in Coconut source)
        if _coconut_case_match_check_0:  #61 (line in Coconut source)
            parsed = _coconut_match_set_name_parsed  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
            return modify(lambda jobs: [Job(parsed, action), *jobs])  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #62 (line in Coconut source)
                _coconut_match_set_name_message = _coconut.unmatched  #62 (line in Coconut source)
                message = _coconut.unmatched  #62 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #62 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #62 (line in Coconut source)
                    _coconut_match_set_name_message = _coconut_match_temp_1[0]  #62 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_case_match_check_0:  #62 (line in Coconut source)
                message = _coconut_match_set_name_message  #62 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
                return StateT.__lift__(throwE(ParseError(message)))  #62 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #60 (line in Coconut source)
                    _coconut.match_already_handled()  #60 (line in Coconut source)
                else:  #60 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #60 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #60 (line in Coconut source)

        raise _coconut_MatchError('case(action, schedule) = match parseOnly(cronSchedule, schedule):', _coconut_case_match_to_0)  #60 (line in Coconut source)

else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 action, schedule', {"action": 'IO[T.Any]', "schedule": 'str', "return": 'StateT[T.List[Job], T.Any, Unit]'})  #54 (line in Coconut source)
    def addJob(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    addJob :: MonadSchedule m => IO () -> Text -> m ()
    -- runs an action on a schedule, which is written as in a crontab
    """  #54 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("schedule" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("action")  #60 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("schedule")  #60 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_2  #60 (line in Coconut source)
                _coconut_match_set_name_schedule = _coconut_match_temp_3  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                action = _coconut_match_set_name_action  #60 (line in Coconut source)
                schedule = _coconut_match_set_name_schedule  #60 (line in Coconut source)

                _coconut_case_match_to_0 = parseOnly(cronSchedule, schedule)  #61 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #61 (line in Coconut source)
                    _coconut_match_set_name_parsed = _coconut.unmatched  #61 (line in Coconut source)
                    parsed = _coconut.unmatched  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #61 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_parsed = _coconut_match_temp_0[0]  #61 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_case_match_check_0:  #61 (line in Coconut source)
                    parsed = _coconut_match_set_name_parsed  #61 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
                    return _coconut_tail_call_of(modify)(lambda jobs: [Job(parsed, action), *jobs])  #61 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #62 (line in Coconut source)
                    if TYPE_CHECKING:  #62 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #62 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut.unmatched  #62 (line in Coconut source)
                        message = _coconut.unmatched  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #62 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #62 (line in Coconut source)
                            _coconut_match_set_name_message = _coconut_match_temp_1[0]  #62 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #62 (line in Coconut source)
                    if _coconut_case_match_check_0:  #62 (line in Coconut source)
                        message = _coconut_match_set_name_message  #62 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
                        return _coconut_tail_call_of(StateT.__lift__)(throwE(ParseError(message)))  #62 (line in Coconut source)


                if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
                    if TYPE_CHECKING:  #60 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #60 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #60 (line in Coconut source)
                            _coconut.match_already_handled()  #60 (line in Coconut source)
                        else:  #60 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #60 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #60 (line in Coconut source)

                raise _coconut_MatchError('case(action, schedule) = match parseOnly(cronSchedule, schedule):', _coconut_case_match_to_0)  #60 (line in Coconut source)


        if _coconut_match_check_0 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addJob', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




@_coconut_tco  #65 (line in Coconut source)
def runScheduleT(s: StateT[T.List[Job], T.Any, T.Any]) -> T.Any:  #65 (line in Coconut source)
    """
    runScheduleT :: ScheduleT m a -> m (Either ScheduleError (a, [Job]))
    -- the last job is first
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(runExceptT)(runStateT(s, []))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runScheduleT)  #65 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def runSchedule(s: Schedule[_coconut_typevar_A_2]) -> Either[ParseError, (_coconut.typing.Tuple[_coconut_typevar_A_2, T.List[Job]])]:  #73 (line in Coconut source)
    """runSchedule :: Schedule a -> Either ScheduleError (a, [Job])"""  #74 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runScheduleT(s))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSchedule)  #73 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def forkJob(job: Job) -> IO[ThreadId]:  #78 (line in Coconut source)
    """
    forkJob :: Job -> IO ThreadId
    -- a thread that starts the job's action whenever its schedule says to
    """  #82 (line in Coconut source)

    @do  #84 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #85 (line in Coconut source)
    async def minute() -> IO[Unit]:  #85 (line in Coconut source)
        start, delay = await findNextMinuteDelay  #86 (line in Coconut source)
        await threadDelay(delay)  #87 (line in Coconut source)
        return (  #88 (line in Coconut source)
            void(forkIO(job.action))  #89 (line in Coconut source)
            if scheduleMatches(job.schedule, start)  #90 (line in Coconut source)
            else pure(()))  #91 (line in Coconut source)


    return _coconut_tail_call_of(forkIO)(forever(minute()))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkJob)  #78 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def execSchedule(s: Schedule[T.Any]) -> IO[T.List[ThreadId]]:  #97 (line in Coconut source)
    """
    execSchedule :: Schedule () -> IO [ThreadId]
    -- starts all of the jobs, or if one's schedule can't be parsed, prints why
    --  and starts none
    """  #102 (line in Coconut source)
    _coconut_case_match_to_1 = runSchedule(s)  #103 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #104 (line in Coconut source)
        _coconut_match_set_name_jobs = _coconut.unmatched  #104 (line in Coconut source)
        jobs = _coconut.unmatched  #104 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #104 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #104 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #104 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #104 (line in Coconut source)
                _coconut_match_set_name_jobs = _coconut_match_temp_5[1]  #104 (line in Coconut source)
                _coconut_case_match_check_1 = True  #104 (line in Coconut source)
    if _coconut_case_match_check_1:  #104 (line in Coconut source)
        jobs = _coconut_match_set_name_jobs  #104 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #104 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((_, jobs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #104 (line in Coconut source)
        return _coconut_tail_call_of(mapM)(forkJob, jobs)  #104 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #105 (line in Coconut source)
            _coconut_match_set_name_e = _coconut.unmatched  #105 (line in Coconut source)
            e = _coconut.unmatched  #105 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #105 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #105 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_6[0]  #105 (line in Coconut source)
                _coconut_case_match_check_1 = True  #105 (line in Coconut source)
        if _coconut_case_match_check_1:  #105 (line in Coconut source)
            e = _coconut_match_set_name_e  #105 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #105 (line in Coconut source)
            return _coconut_tail_call_of(print(e).__fmap__)(lambda _: [])  #105 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #103 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #103 (line in Coconut source)
                _coconut.match_already_handled()  #103 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #103 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #103 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_1))[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #103 (line in Coconut source)
                    _coconut.match_already_handled()  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #103 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #103 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #103 (line in Coconut source)

    raise _coconut_MatchError('match runSchedule(s):', _coconut_case_match_to_1)  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(execSchedule)  #97 (line in Coconut source)


__all__ = [  #108 (line in Coconut source)
    "Job",  #109 (line in Coconut source)
    "ParseError",  #110 (line in Coconut source)
    "addJob",  #111 (line in Coconut source)
    "runScheduleT",  #112 (line in Coconut source)
    "runSchedule",  #113 (line in Coconut source)
    "forkJob",  #114 (line in Coconut source)
    "execSchedule",  #115 (line in Coconut source)
    "ScheduleError",  #116 (line in Coconut source)
    "ScheduleT",  #117 (line in Coconut source)
    "Schedule"]  #118 (line in Coconut source)
