#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f13d856

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Haxl/Core/Run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Run: runs computations, by going on with whichever ones can, and
fetching everything that they are waiting for when none can.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnSTM  #10 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #11 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #11 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #11 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #11 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #11 (line in Coconut source)
from prelude.Haxl.Core.Exception import CriticalError  #14 (line in Coconut source)
from prelude.Haxl.Core.Exception import LogicBug  #14 (line in Coconut source)
from prelude.Haxl.Core.Fetch import _addStats  #15 (line in Coconut source)
from prelude.Haxl.Core.Fetch import performRequestStore  #15 (line in Coconut source)
from prelude.Haxl.Core.Flags import ReportFetchStats  #16 (line in Coconut source)
from prelude.Haxl.Core.Flags import testReportFlag  #16 (line in Coconut source)
from prelude.Haxl.Core.Monad import Blocked  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import CompleteReq  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import Done  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import Env  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVar  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVarEmpty  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVarFull  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import JobList  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import Ok  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import Raised  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import Result  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import ResultVal  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import Throw  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import ThrowHaxl  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import ThrowIO  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import addJob  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import appendJobList  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import asHaxl  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import modifyRef  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import readRef  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import runStep  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import writeRef  #17 (line in Coconut source)
from prelude.Haxl.Core.Monad import writesOf  #17 (line in Coconut source)
from prelude.base.types import Just  #40 (line in Coconut source)
from prelude.Haxl.Core.Profile import isProfiling  #41 (line in Coconut source)
from prelude.Haxl.Core.Profile import profileCont  #41 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import getSummaryMapFromRCMap  #42 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import isEmpty  #42 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import noRequests  #42 (line in Coconut source)
from prelude.Haxl.Core.Stats import FetchWait  #43 (line in Coconut source)
from prelude.Haxl.Core.Stats import _now  #43 (line in Coconut source)


class ReadingCompletionsFailed(LogicBug):  #46 (line in Coconut source)
    """Nothing can finish the requests that are being waited for any more."""  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def runHaxl(e: Env[T.Any, T.Any], action: T.Any) -> IO[T.Any]:  #50 (line in Coconut source)
    """
    runHaxl :: Monoid w => Env u w -> GenHaxl u w a -> IO a
    -- runs a computation. An environment remembers everything that was
    --  fetched, so a new one should be made for each thing that a program does,
    --  such as answering a request
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _running(e, action)[0])  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runHaxl)  #50 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def runHaxlWithWrites(e: Env[T.Any, T.Any], action: T.Any) -> IO[(_coconut.typing.Tuple[T.Any, T.Any])]:  #60 (line in Coconut source)
    """
    runHaxlWithWrites :: Monoid w => Env u w -> GenHaxl u w a -> IO (a, w)
    -- also gives everything that was written (which is mempty if nothing was)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _running(e, action))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runHaxlWithWrites)  #60 (line in Coconut source)


def _running(e: Env, action: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #68 (line in Coconut source)
    result: IVar[T.Any] = IVar()  #69 (line in Coconut source)
    _schedule(result, e, asHaxl(action), result, ())  #70 (line in Coconut source)
    writeRef(e.writeLogsRef, mempty)  #71 (line in Coconut source)
    unmemoized = readRef(e.writeLogsRefNoMemo)  #72 (line in Coconut source)
    writeRef(e.writeLogsRefNoMemo, mempty)  #73 (line in Coconut source)
    _coconut_case_match_to_0 = result.contents  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #75 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, IVarFull if TYPE_CHECKING or _coconut_type(IVarFull) is _coconut_type else _coconut_checkable(IVarFull))  #75 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #75 (line in Coconut source)
            _coconut_match_set_name_ok = _coconut.unmatched  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #75 (line in Coconut source)
            ok = _coconut.unmatched  #75 (line in Coconut source)
            x = _coconut.unmatched  #75 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, IVarFull if TYPE_CHECKING or _coconut_type(IVarFull) is _coconut_type else _coconut_checkable(IVarFull))):  #75 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, IVarFull, 'IVarFull', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #75 (line in Coconut source)
                _coconut_match_set_name_ok = _coconut_match_temp_0[0]  #75 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Ok if TYPE_CHECKING or _coconut_type(Ok) is _coconut_type else _coconut_checkable(Ok)):  #75 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Ok, 'Ok', 2)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #75 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #75 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #75 (line in Coconut source)
        if _coconut_case_match_check_0:  #75 (line in Coconut source)
            ok = _coconut_match_set_name_ok  #75 (line in Coconut source)
            x = _coconut_match_set_name_x  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            assert _coconut.isinstance(ok, Ok)  #75 (line in Coconut source)
        return (x, (mappend)(writesOf(ok), unmemoized))  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut.unmatched  #77 (line in Coconut source)
                exc = _coconut.unmatched  #77 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, IVarFull if TYPE_CHECKING or _coconut_type(IVarFull) is _coconut_type else _coconut_checkable(IVarFull))):  #77 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, IVarFull, 'IVarFull', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #77 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #77 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, ThrowHaxl if TYPE_CHECKING or _coconut_type(ThrowHaxl) is _coconut_type else _coconut_checkable(ThrowHaxl)):  #77 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ThrowHaxl, 'ThrowHaxl', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_5[0]  #77 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_case_match_check_0:  #77 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
            raise exc  #78 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut.unmatched  #79 (line in Coconut source)
                exc = _coconut.unmatched  #79 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, IVarFull if TYPE_CHECKING or _coconut_type(IVarFull) is _coconut_type else _coconut_checkable(IVarFull))):  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, IVarFull, 'IVarFull', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #79 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #79 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6[0]  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, ThrowIO if TYPE_CHECKING or _coconut_type(ThrowIO) is _coconut_type else _coconut_checkable(ThrowIO)):  #79 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, ThrowIO, 'ThrowIO', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_exc = _coconut_match_temp_8[0]  #79 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_case_match_check_0:  #79 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
            raise exc  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        raise CriticalError("runHaxl: missing result")  #82 (line in Coconut source)


# Each of these goes on until the result (goal) is known:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #68 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _schedule(  #88 (line in Coconut source)
    goal: IVar[T.Any],  #89 (line in Coconut source)
    e: Env,  #90 (line in Coconut source)
    action: T.Any,  #91 (line in Coconut source)
    ivar: IVar[T.Any],  #92 (line in Coconut source)
    jobs: JobList  #93 (line in Coconut source)
    ) -> None:  #94 (line in Coconut source)
    """Runs a job, and then the others."""  #95 (line in Coconut source)
    step = profileCont(action, e) if isProfiling(e) else runStep(e, action)  #96 (line in Coconut source)
    _coconut_case_match_to_1 = step  #97 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_match_set_name_waitingFor = _coconut.unmatched  #98 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut.unmatched  #98 (line in Coconut source)
        waitingFor = _coconut.unmatched  #98 (line in Coconut source)
        cont = _coconut.unmatched  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Blocked if TYPE_CHECKING or _coconut_type(Blocked) is _coconut_type else _coconut_checkable(Blocked)):  #98 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Blocked, 'Blocked', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_waitingFor = _coconut_match_temp_9[0]  #98 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_match_temp_9[1]  #98 (line in Coconut source)
            _coconut_case_match_check_1 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_1:  #98 (line in Coconut source)
        waitingFor = _coconut_match_set_name_waitingFor  #98 (line in Coconut source)
        cont = _coconut_match_set_name_cont  #98 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #98 (line in Coconut source)
        addJob(e, cont, ivar, waitingFor)  #99 (line in Coconut source)
        return _coconut_tail_call_of(_reschedule)(goal, e, jobs)  #100 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #101 (line in Coconut source)
        if TYPE_CHECKING:  #101 (line in Coconut source)
            assert not _coconut.isinstance(step, _coconut.unhandled_data_type(Blocked, 2)[0] or Blocked)  #101 (line in Coconut source)
        return _coconut_tail_call_of(_finish)(goal, e, ivar, _resultOf(e, step), jobs)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schedule)  #88 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _resultOf(e: Env, step: Result) -> ResultVal[T.Any]:  #105 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Done, 'Done', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Throw, 'Throw', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Raised, 'Raised', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        if _coconut.isinstance(step, Done):  #107 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Done)(step))[0]  #107 (line in Coconut source)
            return Ok(x, Just(readRef(e.writeLogsRef)))  #107 (line in Coconut source)
        if _coconut.isinstance(step, Throw):  #108 (line in Coconut source)
            _coconut_case_exc_0 = _coconut.data_fields_tuple(_coconut.fields_of(Throw)(step))[0]  #108 (line in Coconut source)
            return ThrowHaxl(_coconut_case_exc_0, Just(readRef(e.writeLogsRef)))  #108 (line in Coconut source)
        if _coconut.isinstance(step, Raised):  #109 (line in Coconut source)
            _coconut_case_exc_1 = _coconut.data_fields_tuple(_coconut.fields_of(Raised)(step))[0]  #109 (line in Coconut source)
            return ThrowIO(_coconut_case_exc_1)  #109 (line in Coconut source)
        raise CriticalError("a computation didn't finish")  #111 (line in Coconut source)


else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('2 e, step', {"e": 'Env', "step": 'Result', "return": 'ResultVal[T.Any]'})  #105 (line in Coconut source)
    def _resultOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #107 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #107 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Done, 'Done', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #107 (line in Coconut source)
                        _coconut_match_check_0 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Done, 'Done', 1, ())  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                e = _coconut_match_set_name_e  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)

                return _coconut_tail_call_of(Ok)(x, Just(readRef(e.writeLogsRef)))  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #108 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Throw if TYPE_CHECKING or _coconut_type(Throw) is _coconut_type else _coconut_checkable(Throw)):  #108 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Throw, 'Throw', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_13[0]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #108 (line in Coconut source)
                        _coconut_match_check_0 = None  #108 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, Throw, 'Throw', 1, ())  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                e = _coconut_match_set_name_e  #108 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #108 (line in Coconut source)

                return _coconut_tail_call_of(ThrowHaxl)(exc, Just(readRef(e.writeLogsRef)))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Raised if TYPE_CHECKING or _coconut_type(Raised) is _coconut_type else _coconut_checkable(Raised)):  #109 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Raised, 'Raised', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #109 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_15[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #109 (line in Coconut source)
                        _coconut_match_check_0 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Raised, 'Raised', 1, ())  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #109 (line in Coconut source)

                return _coconut_tail_call_of(ThrowIO)(exc)  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                raise CriticalError("a computation didn't finish")  #111 (line in Coconut source)



        if not _coconut_match_check_0:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resultOf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #105 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _finish(  #114 (line in Coconut source)
    goal: IVar[T.Any],  #115 (line in Coconut source)
    e: Env,  #116 (line in Coconut source)
    ivar: IVar[T.Any],  #117 (line in Coconut source)
    result: ResultVal[T.Any],  #118 (line in Coconut source)
    jobs: JobList  #119 (line in Coconut source)
    ) -> None:  #120 (line in Coconut source)
    _coconut_case_match_to_2 = ivar.contents  #121 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #122 (line in Coconut source)
    if TYPE_CHECKING:  #122 (line in Coconut source)
        _coconut_match_set_name_waiting = _coconut.unmatched  #122 (line in Coconut source)
        waiting = _coconut.unmatched  #122 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, IVarEmpty if TYPE_CHECKING or _coconut_type(IVarEmpty) is _coconut_type else _coconut_checkable(IVarEmpty)):  #122 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, IVarEmpty, 'IVarEmpty', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #122 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_match_temp_16[0]  #122 (line in Coconut source)
            _coconut_case_match_check_2 = True  #122 (line in Coconut source)
    if _coconut_case_match_check_2:  #122 (line in Coconut source)
        waiting = _coconut_match_set_name_waiting  #122 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #122 (line in Coconut source)
        ivar.fill(IVarFull(result))  #123 (line in Coconut source)
        if ivar is goal:  #124 (line in Coconut source)
            # (what's left could go on if the environment is used again)
            modifyRef(e.runQueueRef, _coconut_partial(appendJobList, jobs))  #126 (line in Coconut source)
            return None  #127 (line in Coconut source)
        return _coconut_tail_call_of(_reschedule)(goal, e, appendJobList(waiting, jobs))  #128 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_reschedule)(goal, e, jobs)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #114 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _reschedule(goal: IVar[T.Any], e: Env, jobs: JobList) -> None:  #133 (line in Coconut source)
    while True:  #133 (line in Coconut source)
        if jobs:  #134 (line in Coconut source)
            job, rest = jobs  #135 (line in Coconut source)
            return _coconut_tail_call_of(_schedule)(goal, job.env, job.action, job.result, rest)  #136 (line in Coconut source)
        queued = readRef(e.runQueueRef)  #137 (line in Coconut source)
        if queued:  #138 (line in Coconut source)
            writeRef(e.runQueueRef, ())  #139 (line in Coconut source)
            try:  #140 (line in Coconut source)
                _coconut_tre_check_0 = _reschedule is _coconut_recursive_func_0  #140 (line in Coconut source)
            except _coconut.NameError:  #140 (line in Coconut source)
                _coconut_tre_check_0 = False  #140 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
                (goal, e, jobs,) = (goal, e, queued,)  #140 (line in Coconut source)
                continue  #140 (line in Coconut source)
            else:  #140 (line in Coconut source)
                return _coconut_tail_call_of(_reschedule)(goal, e, queued)  #140 (line in Coconut source)

        return _coconut_tail_call_of(_emptyRunQueue)(goal, e)  #141 (line in Coconut source)
        return None  #133 (line in Coconut source)


_coconut_recursive_func_0 = _reschedule  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reschedule)  #133 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _emptyRunQueue(goal: IVar[T.Any], e: Env) -> None:  #144 (line in Coconut source)
    """When there's nothing to go on with, looks for results, or else fetches some."""  #145 (line in Coconut source)
    while True:  #144 (line in Coconut source)
        jobs = _checkCompletions(e)  #146 (line in Coconut source)
        if jobs:  #147 (line in Coconut source)
            return _coconut_tail_call_of(_reschedule)(goal, e, jobs)  #148 (line in Coconut source)
        requests = readRef(e.reqStoreRef)  #149 (line in Coconut source)
        if isEmpty(requests):  #150 (line in Coconut source)
            _waitCompletions(e)  #151 (line in Coconut source)
        else:  #152 (line in Coconut source)
            writeRef(e.reqStoreRef, noRequests)  #153 (line in Coconut source)
            performRequestStore(e, requests)  #154 (line in Coconut source)
            if not e.flags.caching:  #155 (line in Coconut source)
                e.dataCache.table.clear()  # NOQA (it's a mutable table)  #156 (line in Coconut source)
        try:  #157 (line in Coconut source)
            _coconut_tre_check_0 = _emptyRunQueue is _coconut_recursive_func_1  #157 (line in Coconut source)
        except _coconut.NameError:  #157 (line in Coconut source)
            _coconut_tre_check_0 = False  #157 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #157 (line in Coconut source)
            continue  #157 (line in Coconut source)
        else:  #157 (line in Coconut source)
            return _coconut_tail_call_of(_emptyRunQueue)(goal, e)  #157 (line in Coconut source)
        return None  #144 (line in Coconut source)


_coconut_recursive_func_1 = _emptyRunQueue  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emptyRunQueue)  #144 (line in Coconut source)


def _checkCompletions(e: Env) -> JobList:  #160 (line in Coconut source)
    """Fills the IVars of what has been fetched, and gives the jobs that were waiting for them."""  #161 (line in Coconut source)
    return reduce(  #162 (line in Coconut source)
        lambda jobs, waiting: appendJobList(waiting, jobs),  #163 (line in Coconut source)
        reversed([_complete(c) for c in _unlinked(_atomically(_takeCompletions(e)))]), ())  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checkCompletions)  #160 (line in Coconut source)


def _unlinked(linked: T.Any) -> _coconut.typing.Sequence[CompleteReq]:  #169 (line in Coconut source)
    return [*(map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate((_coconut.operator.itemgetter((1))), linked))),]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #169 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _takeCompletions(e: Env) -> STM[T.Any]:  #173 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(e.completions).__bind__)(  #173 (line in Coconut source)
        lambda done: writeTVar(e.completions, ()).__fmap__(const(done)))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_takeCompletions)  #173 (line in Coconut source)


def _complete(completed: CompleteReq) -> JobList:  #178 (line in Coconut source)
    _coconut_case_match_to_3 = completed.ivar.contents  #179 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        _coconut_match_set_name_jobs = _coconut.unmatched  #180 (line in Coconut source)
        jobs = _coconut.unmatched  #180 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, IVarEmpty if TYPE_CHECKING or _coconut_type(IVarEmpty) is _coconut_type else _coconut_checkable(IVarEmpty)):  #180 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_3, IVarEmpty, 'IVarEmpty', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #180 (line in Coconut source)
            _coconut_match_set_name_jobs = _coconut_match_temp_17[0]  #180 (line in Coconut source)
            _coconut_case_match_check_3 = True  #180 (line in Coconut source)
    if _coconut_case_match_check_3:  #180 (line in Coconut source)
        jobs = _coconut_match_set_name_jobs  #180 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #180 (line in Coconut source)
        completed.ivar.fill(IVarFull(completed.result))  #181 (line in Coconut source)
        return jobs  #182 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #183 (line in Coconut source)
        return ()  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_complete)  #178 (line in Coconut source)


def _waitCompletions(e: Env) -> None:  #187 (line in Coconut source)
    waiting = readTVar(e.completions).__bind__(  #188 (line in Coconut source)
        lambda done: STM.__pure__(()) if done else retry)  #189 (line in Coconut source)
    if not testReportFlag(ReportFetchStats(), e.flags.report):  #191 (line in Coconut source)
        _atomically(waiting)  #192 (line in Coconut source)
    elif not _atomically(readTVar(e.completions)):  #193 (line in Coconut source)
        requests = getSummaryMapFromRCMap(readRef(e.submittedReqsRef))  #194 (line in Coconut source)
        start = _now()  #195 (line in Coconut source)
        _atomically(waiting)  #196 (line in Coconut source)
        _addStats(e, FetchWait(requests, start, _now() - start))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_waitCompletions)  #187 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #200 (line in Coconut source)

def _atomically(stm: STM[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #200 (line in Coconut source)
    try:  #201 (line in Coconut source)
        return unIO(atomically(stm))  #202 (line in Coconut source)
    except BlockedIndefinitelyOnSTM as exc:  #203 (line in Coconut source)
        raise ReadingCompletionsFailed(  #204 (line in Coconut source)
            "a data source hasn't answered some of its requests, and now it can't"  #205 (line in Coconut source)
            ) from exc  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #200 (line in Coconut source)


__all__ = [  #209 (line in Coconut source)
    "ReadingCompletionsFailed",  #210 (line in Coconut source)
    "runHaxl",  #211 (line in Coconut source)
    "runHaxlWithWrites"]  #212 (line in Coconut source)
