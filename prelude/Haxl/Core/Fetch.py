#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9473e82

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Haxl/Core/Fetch.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Fetch: requests, the cache of their results, and fetching the ones
that are waiting.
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


from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #12 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #12 (line in Coconut source)
from prelude.Haxl.Core.DataCache import _put  #13 (line in Coconut source)
from prelude.Haxl.Core.DataCache import CacheEntry  #13 (line in Coconut source)
from prelude.Haxl.Core.DataCache import found  #13 (line in Coconut source)
from prelude.Haxl.Core.DataSource import AsyncFetch  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import BackgroundFetch  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import BlockedFetch  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import DataSource  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import IgnoredForStatsFailure  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import PerformFetch  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import ResultVar  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import SubmitImmediately  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import SyncFetch  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import dataSourceName  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import setError  #14 (line in Coconut source)
from prelude.Haxl.Core.DataSource import sourceOf  #14 (line in Coconut source)
from prelude.Haxl.Core.Exception import DataSourceError  #24 (line in Coconut source)
from prelude.Haxl.Core.Exception import _attempted  #24 (line in Coconut source)
from prelude.Haxl.Core.Flags import ReportFetchStack  #25 (line in Coconut source)
from prelude.Haxl.Core.Flags import ReportFetchStats  #25 (line in Coconut source)
from prelude.Haxl.Core.Flags import ReportOutgoneFetches  #25 (line in Coconut source)
from prelude.Haxl.Core.Flags import testReportFlag  #25 (line in Coconut source)
from prelude.Haxl.Core.Monad import Blocked  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import CompleteReq  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import DataCacheItem  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import DataCacheLookup  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import Done  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import Env  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import GenHaxl  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVar  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVarEmpty  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVarFull  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import Result  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import ResultVal  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import ThrowHaxl  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import ThrowIO  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import atomicModifyRef  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import done  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import eitherToResult  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import eitherToResultThrowIO  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import getIVar  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import modifyRef  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import newRef  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import nextCallId  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import nextId  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import raising  #31 (line in Coconut source)
from prelude.Haxl.Core.Monad import readRef  #31 (line in Coconut source)
from prelude.Haxl.Core.Profile import addProfileFetch  #58 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import BlockedFetches  #59 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import RequestStore  #59 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import addRequest  #59 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import addToCountMap  #59 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import contents  #59 (line in Coconut source)
from prelude.Haxl.Core.RequestStore import subFromCountMap  #59 (line in Coconut source)
from prelude.Haxl.Core.StateStore import stateGet  #62 (line in Coconut source)
from prelude.Haxl.Core.Stats import CallId  #63 (line in Coconut source)
from prelude.Haxl.Core.Stats import FetchBatch  #63 (line in Coconut source)
from prelude.Haxl.Core.Stats import FetchCall  #63 (line in Coconut source)
from prelude.Haxl.Core.Stats import FetchDataSourceStats  #63 (line in Coconut source)
from prelude.Haxl.Core.Stats import FetchStats  #63 (line in Coconut source)
from prelude.Haxl.Core.Stats import Stats  #63 (line in Coconut source)
from prelude.Haxl.Core.Stats import Timestamp  #63 (line in Coconut source)
from prelude.Haxl.Core.Stats import _now  #63 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _reports(e: Env, flag: T.Any) -> bool:  #75 (line in Coconut source)
    return _coconut_tail_call_of(testReportFlag)(flag, e.flags.report)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reports)  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _addStats(e: Env, stats: FetchStats) -> Unit:  #78 (line in Coconut source)
    return _coconut_tail_call_of(atomicModifyRef)(e.statsRef, lambda s: Stats([stats, *s.fetches]))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addStats)  #78 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _resultVar(e: Env, ivar: IVar[T.Any], source: type) -> ResultVar[T.Any]:  #82 (line in Coconut source)
    return _coconut_tail_call_of(ResultVar)(  #82 (line in Coconut source)
        lambda result, _: IO(lambda: _complete(e, ivar, source, eitherToResult(result))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resultVar)  #82 (line in Coconut source)


def _complete(e: Env, ivar: IVar[T.Any], source: type, result: ResultVal[T.Any]) -> Unit:  #87 (line in Coconut source)
    _completed(e, ivar, result)  #88 (line in Coconut source)
    if _reports(e, ReportOutgoneFetches()):  #89 (line in Coconut source)
        atomicModifyRef(e.submittedReqsRef, _coconut_partial(subFromCountMap, source, 1))  #90 (line in Coconut source)
    return ()  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_complete)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _completed(  #94 (line in Coconut source)
    e: Env,  #95 (line in Coconut source)
    ivar: IVar[T.Any],  #96 (line in Coconut source)
    result: ResultVal[T.Any]  #97 (line in Coconut source)
    ) -> Unit:  #98 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(  #98 (line in Coconut source)
        modifyTVar(e.completions, lambda rest: (CompleteReq(result, ivar), rest))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_completed)  #94 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def dataFetch(req: DataSource[_coconut_typevar_A_0]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_0]:  #103 (line in Coconut source)
    """
    dataFetch :: (DataSource u r, Request r a) => r a -> GenHaxl u w a
    -- the result of a request, which is only fetched the first time, and
    --  together with all of the others that can be made at the same time
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(dataFetchWithShow)((show, show), req)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFetch)  #103 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def dataFetchWithShow(  #112 (line in Coconut source)
    shows: (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], str], _coconut.typing.Callable[[T.Any], str]]),  #113 (line in Coconut source)
    req: DataSource[_coconut_typevar_A_1]  #114 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_1]:  #115 (line in Coconut source)
    """
    dataFetchWithShow
        :: (DataSource u r, Eq (r a), Hashable (r a), Typeable (r a))
        => ShowReq r a -> r a -> GenHaxl u w a
    -- dataFetch, given functions for showing the request and its result
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _fetching(e, req, *shows))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFetchWithShow)  #112 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _fetching(  #125 (line in Coconut source)
    e: Env,  #126 (line in Coconut source)
    req: T.Any,  #127 (line in Coconut source)
    showReq: _coconut.typing.Callable[[T.Any], str],  #128 (line in Coconut source)
    showRes: _coconut.typing.Callable[[T.Any], str]  #129 (line in Coconut source)
    ) -> Result:  #130 (line in Coconut source)
    item: DataCacheItem = found(req, e.dataCache)  #131 (line in Coconut source)
    if item is None:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_fetchingNew)(e, req, CacheEntry(  #133 (line in Coconut source)
            req, showReq, showRes, DataCacheItem(IVar(), nextCallId(e))))  #134 (line in Coconut source)
    addProfileFetch(e, item.callId, True)  #136 (line in Coconut source)
    _coconut_case_match_to_0 = item.ivar.contents  #137 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #138 (line in Coconut source)
    if TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #138 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #138 (line in Coconut source)
        result = _coconut.unmatched  #138 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, IVarFull if TYPE_CHECKING or _coconut_type(IVarFull) is _coconut_type else _coconut_checkable(IVarFull)):  #138 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, IVarFull, 'IVarFull', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #138 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_0[0]  #138 (line in Coconut source)
            _coconut_case_match_check_0 = True  #138 (line in Coconut source)
    if _coconut_case_match_check_0:  #138 (line in Coconut source)
        result = _coconut_match_set_name_result  #138 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
        if e.flags.trace >= 3:  #139 (line in Coconut source)
            print(  #140 (line in Coconut source)
                ("Cached error: " if (isinstance)(result, (ThrowHaxl, ThrowIO))  #141 (line in Coconut source)
                 else "Cached request: ") + showReq(req))  #142 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, result)  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IVarEmpty if TYPE_CHECKING or _coconut_type(IVarEmpty) is _coconut_type else _coconut_checkable(IVarEmpty)):  #145 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, IVarEmpty, 'IVarEmpty', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #145 (line in Coconut source)
                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            return _coconut_tail_call_of(Blocked)(item.ivar, getIVar(item.ivar))  #146 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #137 (line in Coconut source)
        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #137 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty):  #137 (line in Coconut source)
                _coconut.match_already_handled()  #137 (line in Coconut source)
            else:  #137 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #137 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #137 (line in Coconut source)
            assert not _coconut.isinstance(item.ivar.contents, (_coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetching)  #125 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _fetchingNew(e: Env, req: T.Any, entry: CacheEntry) -> Result:  #149 (line in Coconut source)
    ivar, callId = entry.item  #150 (line in Coconut source)
    _put(e.dataCache, entry)  #151 (line in Coconut source)
    if _reports(e, ReportFetchStack()):  #152 (line in Coconut source)
        _addStats(e, FetchCall(  #153 (line in Coconut source)
            entry.showReq(req), list(e.profCurrent.profLabelStack), callId))  #154 (line in Coconut source)
    addProfileFetch(e, callId, False)  #156 (line in Coconut source)
    _coconut_case_match_to_1 = _fallback(e, req)  #157 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #158 (line in Coconut source)
    if TYPE_CHECKING:  #158 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #158 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #158 (line in Coconut source)
        result = _coconut.unmatched  #158 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #158 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #158 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_2[0]  #158 (line in Coconut source)
            _coconut_case_match_check_1 = True  #158 (line in Coconut source)
    if _coconut_case_match_check_1:  #158 (line in Coconut source)
        result = _coconut_match_set_name_result  #158 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #158 (line in Coconut source)
        _completed(e, ivar, result)  #159 (line in Coconut source)
        if _reports(e, ReportFetchStats()):  #160 (line in Coconut source)
            _addFallbackStats(e, callId, req, result)  #161 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #162 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #162 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #162 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #162 (line in Coconut source)
                _coconut_case_match_check_1 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #162 (line in Coconut source)
            _submit(e, req, ivar, callId)  #163 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #157 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #157 (line in Coconut source)
                _coconut.match_already_handled()  #157 (line in Coconut source)
            else:  #157 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #157 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #157 (line in Coconut source)

    return _coconut_tail_call_of(Blocked)(ivar, getIVar(ivar))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetchingNew)  #149 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _submit(e: Env, req: T.Any, ivar: IVar[T.Any], callId: CallId) -> Unit:  #167 (line in Coconut source)
    source = sourceOf(type(req))  #168 (line in Coconut source)
    fetch = BlockedFetch(req, _resultVar(e, ivar, source))  #169 (line in Coconut source)
    _coconut_case_match_to_2 = source.__schedulerHint__(stateGet(source, e.states), e.userEnv)  #170 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, SubmitImmediately if TYPE_CHECKING or _coconut_type(SubmitImmediately) is _coconut_type else _coconut_checkable(SubmitImmediately)):  #171 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, SubmitImmediately, 'SubmitImmediately', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #171 (line in Coconut source)
            _coconut_case_match_check_2 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #171 (line in Coconut source)
        return _coconut_tail_call_of(performFetches)(e, [BlockedFetches(source, [fetch,], [callId,]),])  #172 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #173 (line in Coconut source)
        return _coconut_tail_call_of(modifyRef)(e.reqStoreRef, _coconut_partial(addRequest, fetch, callId))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_submit)  #167 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _lookedUp(fallback: Maybe[DataCacheLookup], req: T.Any) -> Maybe[ResultVal[T.Any]]:  #177 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #177 (line in Coconut source)
            if _coconut.isinstance(fallback, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #177 (line in Coconut source)
                pass  #177 (line in Coconut source)
            elif _coconut.isinstance(fallback, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #177 (line in Coconut source)
                _coconut.match_unhandled(fallback)  #177 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(fallback))[0]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(DataCacheLookup, 1)[0] or DataCacheLookup):  #177 (line in Coconut source)
                    pass  #177 (line in Coconut source)
                else:  #177 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #177 (line in Coconut source)
            else:  #177 (line in Coconut source)
                _coconut.match_must_be_total(fallback)  #177 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DataCacheLookup, 'DataCacheLookup', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(fallback, Just) and _coconut.bool():  #179 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(fallback))[0]  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, DataCacheLookup)  #179 (line in Coconut source)
            look = _coconut.data_fields_tuple(_coconut.fields_of(DataCacheLookup)(_coconut_case_item_0))[0]  #179 (line in Coconut source)
            return unIO(look(req))  #179 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #180 (line in Coconut source)
        if _coconut.is_instance(fallback, _coconut_case_instance_0):  #180 (line in Coconut source)
            return nothing  #180 (line in Coconut source)


        raise _coconut.NotImplementedError  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    @_coconut_match_params('1 fallback, req', {"fallback": 'Maybe[DataCacheLookup]', "req": 'T.Any', "return": 'Maybe[ResultVal[T.Any]]'})  #177 (line in Coconut source)
    def _lookedUp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #177 (line in Coconut source)
        if not _coconut_match_check_0:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #179 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_6  #179 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #179 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #179 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, DataCacheLookup if TYPE_CHECKING or _coconut_type(DataCacheLookup) is _coconut_type else _coconut_checkable(DataCacheLookup)):  #179 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, DataCacheLookup, 'DataCacheLookup', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #179 (line in Coconut source)
                                _coconut_match_set_name_look = _coconut_match_temp_9[0]  #179 (line in Coconut source)
                                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                    _coconut_match_check_0 = True  #179 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #179 (line in Coconut source)
                                _coconut_match_check_0 = None  #179 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, DataCacheLookup, 'DataCacheLookup', 1, ())  #179 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #179 (line in Coconut source)
                        _coconut_match_check_0 = None  #179 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                look = _coconut_match_set_name_look  #179 (line in Coconut source)
                req = _coconut_match_set_name_req  #179 (line in Coconut source)

                return _coconut_tail_call_of(unIO)(look(req))  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 2:  #180 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #180 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #180 (line in Coconut source)
                        _coconut_match_check_0 = None  #180 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)

                return nothing  #180 (line in Coconut source)



        if not _coconut_match_check_0:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lookedUp', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #177 (line in Coconut source)




@_coconut_tco  #183 (line in Coconut source)
def _fallback(e: Env, req: T.Any) -> Maybe[ResultVal[T.Any]]:  #183 (line in Coconut source)
    return _coconut_tail_call_of(_lookedUp)(  #183 (line in Coconut source)
        e.dataCacheFetchFallback, req)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fallback)  #183 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _addFallbackStats(  #188 (line in Coconut source)
    e: Env,  #189 (line in Coconut source)
    callId: CallId,  #190 (line in Coconut source)
    req: T.Any,  #191 (line in Coconut source)
    result: ResultVal[T.Any]  #192 (line in Coconut source)
    ) -> Unit:  #193 (line in Coconut source)
    _coconut_where_failures_0 = _failuresOf(e, req, result)  #198 (line in Coconut source)


    return _coconut_tail_call_of(_addStats)(e, FetchBatch(  #194 (line in Coconut source)
        dataSourceName(sourceOf(type(req))), 1, _now(), 0, *_coconut_where_failures_0,  #195 (line in Coconut source)
        nextId(e.statsBatchIdRef), [callId,]))  #196 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addFallbackStats)  #188 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _failuresOf(e: Env, req: T.Any, result: ResultVal[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #201 (line in Coconut source)
        """How many failures a result is, and how many ignored ones."""  #201 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, ThrowHaxl, 'ThrowHaxl', 2)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ThrowIO, 'ThrowIO', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        if _coconut.isinstance(result, ThrowHaxl):  #204 (line in Coconut source)
            _coconut_case_exc_0 = _coconut.data_fields_tuple(_coconut.fields_of(ThrowHaxl)(result))[0]  #204 (line in Coconut source)
            return _failureCount(e, req, Left(_coconut_case_exc_0))  #204 (line in Coconut source)
        if _coconut.isinstance(result, ThrowIO):  #205 (line in Coconut source)
            _coconut_case_exc_1 = _coconut.data_fields_tuple(_coconut.fields_of(ThrowIO)(result))[0]  #205 (line in Coconut source)
            return _failureCount(e, req, Left(_coconut_case_exc_1))  #205 (line in Coconut source)
        return (0, 0)  #206 (line in Coconut source)


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('3 e, req, result', {"e": 'Env', "req": 'T.Any', "result": 'ResultVal[T.Any]', "return": '(_coconut.typing.Tuple[int, int])'})  #201 (line in Coconut source)
    def _failuresOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """How many failures a result is, and how many ignored ones."""  #201 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_1:  #204 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("e" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #204 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #204 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #204 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ThrowHaxl if TYPE_CHECKING or _coconut_type(ThrowHaxl) is _coconut_type else _coconut_checkable(ThrowHaxl)):  #204 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ThrowHaxl, 'ThrowHaxl', 2)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #204 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_13[0]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_1 = True  #204 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #204 (line in Coconut source)
                        _coconut_match_check_1 = None  #204 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, ThrowHaxl, 'ThrowHaxl', 2, ())  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                e = _coconut_match_set_name_e  #204 (line in Coconut source)
                req = _coconut_match_set_name_req  #204 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #204 (line in Coconut source)

                return _coconut_tail_call_of(_failureCount)(e, req, Left(exc))  #204 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("e" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #205 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #205 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #205 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ThrowIO if TYPE_CHECKING or _coconut_type(ThrowIO) is _coconut_type else _coconut_checkable(ThrowIO)):  #205 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ThrowIO, 'ThrowIO', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_15[0]  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_1 = True  #205 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #205 (line in Coconut source)
                        _coconut_match_check_1 = None  #205 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, ThrowIO, 'ThrowIO', 1, ())  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                e = _coconut_match_set_name_e  #205 (line in Coconut source)
                req = _coconut_match_set_name_req  #205 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #205 (line in Coconut source)

                return _coconut_tail_call_of(_failureCount)(e, req, Left(exc))  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            if _coconut_match_args_len == 3:  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)

                return (0, 0)  #206 (line in Coconut source)



        if not _coconut_match_check_1:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _failuresOf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #201 (line in Coconut source)




if TYPE_CHECKING:  #209 (line in Coconut source)
    def _failureCount(e: Env, req: T.Any, result: Either[BaseException, T.Any]) -> (_coconut.typing.Tuple[int, int]):  #209 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #211 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #211 (line in Coconut source)
            return (  #213 (line in Coconut source)
                (0, 1)  #212 (line in Coconut source)
                if type(req).__classifyFailure__(e.userEnv, req, exc) == IgnoredForStatsFailure()  #213 (line in Coconut source)
                else (1, 0))  #214 (line in Coconut source)
        return (0, 0)  #216 (line in Coconut source)


else:  #209 (line in Coconut source)
    @_coconut_match_params('3 e, req, result', {"e": 'Env', "req": 'T.Any', "result": 'Either[BaseException, T.Any]', "return": '(_coconut.typing.Tuple[int, int])'})  #209 (line in Coconut source)
    def _failureCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not _coconut_match_check_2:  #211 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("e" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #211 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #211 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_17[0]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_2 = True  #211 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #211 (line in Coconut source)
                        _coconut_match_check_2 = None  #211 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, Left, 'Left', 1, ())  #211 (line in Coconut source)
            if _coconut_match_check_2:  #211 (line in Coconut source)
                e = _coconut_match_set_name_e  #211 (line in Coconut source)
                req = _coconut_match_set_name_req  #211 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #211 (line in Coconut source)

                return (  #213 (line in Coconut source)
                    (0, 1)  #212 (line in Coconut source)
                    if type(req).__classifyFailure__(e.userEnv, req, exc) == IgnoredForStatsFailure()  #213 (line in Coconut source)
                    else (1, 0))  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #216 (line in Coconut source)
            if _coconut_match_args_len == 3:  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_2 = True  #216 (line in Coconut source)
            if _coconut_match_check_2:  #216 (line in Coconut source)

                return (0, 0)  #216 (line in Coconut source)



        if not _coconut_match_check_2:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _failureCount', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #209 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #219 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def uncachedRequest(req: DataSource[_coconut_typevar_A_2]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_2]:  #219 (line in Coconut source)
    """
    uncachedRequest :: (DataSource u r, Request r a) => r a -> GenHaxl u w a
    -- a request that is really made every time, such as one that changes something
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: dataFetch(req) if e.flags.recording else _uncached(e, req))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncachedRequest)  #219 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _uncached(e: Env, req: T.Any) -> Result:  #227 (line in Coconut source)
    ivar: IVar[T.Any] = IVar()  #228 (line in Coconut source)
    fetch = BlockedFetch(req, _resultVar(e, ivar, sourceOf(type(req))))  #229 (line in Coconut source)
    modifyRef(e.reqStoreRef, _coconut_partial(addRequest, fetch, nextCallId(e)))  #230 (line in Coconut source)
    return _coconut_tail_call_of(Blocked)(ivar, getIVar(ivar))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncached)  #227 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def cacheResult(req: T.Any, io: IO[_coconut_typevar_A_3]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_3]:  #234 (line in Coconut source)
    """
    cacheResult :: Request r a => r a -> IO a -> GenHaxl u w a
    -- does something in IO, and remembers its result as the request's. That
    --  happens immediately, so it had better not take long
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(cacheResultWithShow)((show, show), req, io)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheResult)  #234 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def cacheResultWithShow(  #243 (line in Coconut source)
    shows: (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], str], _coconut.typing.Callable[[T.Any], str]]),  #244 (line in Coconut source)
    req: T.Any,  #245 (line in Coconut source)
    io: IO[_coconut_typevar_A_4]  #246 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_4]:  #247 (line in Coconut source)
    """
    cacheResultWithShow
        :: (Eq (r a), Hashable (r a), Typeable (r a))
        => ShowReq r a -> r a -> IO a -> GenHaxl u w a
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _cachingResult(e, shows, req, io))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheResultWithShow)  #243 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _cachingResult(  #256 (line in Coconut source)
    e: Env,  #257 (line in Coconut source)
    shows: (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], str], _coconut.typing.Callable[[T.Any], str]]),  #258 (line in Coconut source)
    req: T.Any,  #259 (line in Coconut source)
    io: IO[T.Any]  #260 (line in Coconut source)
    ) -> Result:  #261 (line in Coconut source)
    item: DataCacheItem = found(req, e.dataCache)  #262 (line in Coconut source)
    if item is None:  #263 (line in Coconut source)
        result: ResultVal[T.Any] = _orElse(  #264 (line in Coconut source)
            _fallback(e, req), lambda: eitherToResultThrowIO(_attempted(io)))  #265 (line in Coconut source)
        _put(e.dataCache, CacheEntry(  #267 (line in Coconut source)
            req, *shows, DataCacheItem(IVar(IVarFull(result)), nextCallId(e))))  #268 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, result)  #270 (line in Coconut source)
    _coconut_case_match_to_3 = item.ivar.contents  #271 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #272 (line in Coconut source)
    if TYPE_CHECKING:  #272 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #272 (line in Coconut source)
        _coconut_match_set_name_known = _coconut.unmatched  #272 (line in Coconut source)
        known = _coconut.unmatched  #272 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, IVarFull if TYPE_CHECKING or _coconut_type(IVarFull) is _coconut_type else _coconut_checkable(IVarFull)):  #272 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, IVarFull, 'IVarFull', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #272 (line in Coconut source)
            _coconut_match_set_name_known = _coconut_match_temp_18[0]  #272 (line in Coconut source)
            _coconut_case_match_check_3 = True  #272 (line in Coconut source)
    if _coconut_case_match_check_3:  #272 (line in Coconut source)
        known = _coconut_match_set_name_known  #272 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #272 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, known)  #273 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #274 (line in Coconut source)
        if TYPE_CHECKING:  #274 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #274 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, IVarEmpty if TYPE_CHECKING or _coconut_type(IVarEmpty) is _coconut_type else _coconut_checkable(IVarEmpty)):  #274 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, IVarEmpty, 'IVarEmpty', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #274 (line in Coconut source)
                _coconut_case_match_check_3 = True  #274 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #274 (line in Coconut source)
            return _coconut_tail_call_of(raising)(e, DataSourceError(  #275 (line in Coconut source)
                shows[0](  #276 (line in Coconut source)
                    req  #277 (line in Coconut source)
                ) + " has a corrupted cache value: these requests are meant to"  #278 (line in Coconut source)
                + " return immediately without an intermediate value. Either"  #279 (line in Coconut source)
                + " the cache was updated incorrectly, or you're calling"  #280 (line in Coconut source)
                + " cacheResult on a query that involves a blocking fetch."))  #281 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #271 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty):  #271 (line in Coconut source)
                _coconut.match_already_handled()  #271 (line in Coconut source)
            else:  #271 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #271 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #271 (line in Coconut source)
            assert not _coconut.isinstance(item.ivar.contents, (_coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty))  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cachingResult)  #256 (line in Coconut source)


if TYPE_CHECKING:  #285 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    def _orElse(x: Maybe[_coconut_typevar_A_5], default: _coconut.typing.Callable[[], _coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #285 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #285 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #285 (line in Coconut source)
                pass  #285 (line in Coconut source)
            else:  #285 (line in Coconut source)
                _coconut.match_must_be_total(x)  #285 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #287 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #287 (line in Coconut source)
            return _coconut_case_x_0  #287 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #288 (line in Coconut source)
            return default()  #288 (line in Coconut source)


        raise _coconut.NotImplementedError  #285 (line in Coconut source)
else:  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    @_coconut_match_params('1 x, default')  #285 (line in Coconut source)
    def _orElse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #285 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
        if not _coconut_match_check_3:  #287 (line in Coconut source)
            if _coconut_match_args_len == 2:  #287 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #287 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #287 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_3 = True  #287 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #287 (line in Coconut source)
                        _coconut_match_check_3 = None  #287 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_20, Just, 'Just', 1, ())  #287 (line in Coconut source)
            if _coconut_match_check_3:  #287 (line in Coconut source)
                x = _coconut_match_set_name_x  #287 (line in Coconut source)

                return x  #287 (line in Coconut source)

        if not _coconut_match_check_3:  #288 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #288 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #288 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_23  #288 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_3 = True  #288 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #288 (line in Coconut source)
                        _coconut_match_check_3 = None  #288 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_22, Nothing, 'Nothing', 0, ())  #288 (line in Coconut source)
            if _coconut_match_check_3:  #288 (line in Coconut source)
                default = _coconut_match_set_name_default  #288 (line in Coconut source)

                return _coconut_tail_call_of(default)()  #288 (line in Coconut source)



        if not _coconut_match_check_3:  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _orElse[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #285 (line in Coconut source)




@_coconut_tco  #291 (line in Coconut source)
def cacheRequest(  #291 (line in Coconut source)
    req: T.Any,  #292 (line in Coconut source)
    result: Either[BaseException, T.Any]  #293 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, Unit]:  #294 (line in Coconut source)
    """
    cacheRequest :: Request req a => req a -> Either SomeException a -> GenHaxl u w ()
    -- says what a request results in, before it's made: Right(x), or except_(exc)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(  #299 (line in Coconut source)
        lambda e: _caching(e, req, result) if found(req, e.dataCache) is None  #300 (line in Coconut source)
        else raising(  #301 (line in Coconut source)
            e, DataSourceError("cacheRequest: request is already in the cache")))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheRequest)  #291 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def dupableCacheRequest(  #307 (line in Coconut source)
    req: T.Any,  #308 (line in Coconut source)
    result: Either[BaseException, T.Any]  #309 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, Unit]:  #310 (line in Coconut source)
    """
    dupableCacheRequest :: Request req a => req a -> Either SomeException a -> GenHaxl u w ()
    -- cacheRequest, which can also replace what a request resulted in
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _caching(e, req, result))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupableCacheRequest)  #307 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _caching(e: Env, req: T.Any, result: Either[BaseException, T.Any]) -> Result:  #318 (line in Coconut source)
    return _coconut_tail_call_of(Done)(  #318 (line in Coconut source)
        _put(e.dataCache, CacheEntry(  #319 (line in Coconut source)
            req, show, show,  #320 (line in Coconut source)
            DataCacheItem(IVar(IVarFull(eitherToResult(result))), nextCallId(e)))))  #321 (line in Coconut source)


# Fetching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caching)  #318 (line in Coconut source)


class _FetchToDo(_coconut.NamedTuple("_FetchToDo", [("batch", 'BlockedFetches'), ("perform", 'PerformFetch')])):  #329 (line in Coconut source)
    """Some requests to the same data source, and how it will fetch them."""  #330 (line in Coconut source)


    __slots__ = ()  #329 (line in Coconut source)
    _coconut_is_data = True  #329 (line in Coconut source)
    __match_args__ = ('batch', 'perform')  #329 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #329 (line in Coconut source)
    def __eq__(self, other):  #329 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #329 (line in Coconut source)
    def __hash__(self):  #329 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        batch: BlockedFetches  #329 (line in Coconut source)
        perform: PerformFetch  #329 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #329 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #329 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #329 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #329 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #329 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (batch, perform,) = _coconut.data_field_getters(2)  #329 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #329 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('batch', 'perform'))  #329 (line in Coconut source)

@_coconut_tco  #333 (line in Coconut source)
def performRequestStore(e: Env, store: RequestStore) -> Unit:  #333 (line in Coconut source)
    """
    performRequestStore :: Env u w -> RequestStore u -> IO ()
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(performFetches)(e, contents(store))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performRequestStore)  #333 (line in Coconut source)


def performFetches(e: Env, batches: _coconut.typing.Sequence[BlockedFetches]) -> Unit:  #340 (line in Coconut source)
    """
    performFetches :: Env u w -> [BlockedFetches u] -> IO ()
    -- asks each data source for a batch of requests
    """  #344 (line in Coconut source)
    start = _now()  #345 (line in Coconut source)
    if e.flags.trace >= 3:  #346 (line in Coconut source)
        for_each(lambda f: print(show(f.req)), [f for b in batches for f in b.fetches])  #347 (line in Coconut source)
    _scheduleFetches(e, [_FetchToDo(b, _howToFetch(e, b)) for b in batches])  #348 (line in Coconut source)
    if e.flags.trace >= 1:  #349 (line in Coconut source)
        print(f"Batch data fetch done ({(_now() - start) / 1000000:.4f}s)")  #350 (line in Coconut source)
    return ()  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performFetches)  #340 (line in Coconut source)


def for_each(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #354 (line in Coconut source)
    """Calls a function that does something with each of some values."""  #355 (line in Coconut source)
    return consume(map(func, xs))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_each)  #354 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _howToFetch(e: Env, batch: BlockedFetches) -> PerformFetch:  #359 (line in Coconut source)
    _coconut_case_match_to_4 = stateGet(batch.source, e.states)  #360 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #361 (line in Coconut source)
    if TYPE_CHECKING:  #361 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #361 (line in Coconut source)
        _coconut_match_set_name_state = _coconut.unmatched  #361 (line in Coconut source)
        state = _coconut.unmatched  #361 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #361 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #361 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_match_temp_25[0]  #361 (line in Coconut source)
            _coconut_case_match_check_4 = True  #361 (line in Coconut source)
    if _coconut_case_match_check_4:  #361 (line in Coconut source)
        state = _coconut_match_set_name_state  #361 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #361 (line in Coconut source)
        perform = (_catching)(batch.source.__fetch__(state, e.flags, e.userEnv))  #362 (line in Coconut source)
        if _reports(e, ReportFetchStats()):  #365 (line in Coconut source)
            return _coconut_tail_call_of(_withStats)(e, batch, perform)  #364 (line in Coconut source)
        return perform  #365 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #368 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #368 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #368 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #368 (line in Coconut source)
                _coconut_case_match_check_4 = True  #368 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #368 (line in Coconut source)
            return _coconut_tail_call_of(SyncFetch)(lambda fetches: IO(lambda: for_each(  #369 (line in Coconut source)
                lambda fetch: unIO(setError(_notInitialized, fetch)), fetches  #370 (line in Coconut source)
                ) or ()))  #371 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #360 (line in Coconut source)
        if TYPE_CHECKING:  #360 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #360 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #360 (line in Coconut source)
                _coconut.match_already_handled()  #360 (line in Coconut source)
            else:  #360 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #360 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #360 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_howToFetch)  #359 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _notInitialized(req: T.Any) -> DataSourceError:  #374 (line in Coconut source)
    return _coconut_tail_call_of(DataSourceError)(  #374 (line in Coconut source)
        f"data source not initialized: {dataSourceName(sourceOf(type(req)))}: {show(req)}")  #375 (line in Coconut source)


# A data source shouldn't throw exceptions, but if it does, all of its requests fail:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notInitialized)  #374 (line in Coconut source)


if TYPE_CHECKING:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def _catching(perform: PerformFetch) -> PerformFetch:  #382 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #382 (line in Coconut source)
            if _coconut.isinstance(perform, _coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch):  #382 (line in Coconut source)
                pass  #382 (line in Coconut source)
            else:  #382 (line in Coconut source)
                _coconut.match_must_be_total(perform)  #382 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #385 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #388 (line in Coconut source)
        if _coconut.isinstance(perform, SyncFetch):  #384 (line in Coconut source)
            _coconut_case_run_0 = _coconut.data_fields_tuple(_coconut.fields_of(SyncFetch)(perform))[0]  #384 (line in Coconut source)
            return SyncFetch(lambda fetches: _failing(fetches, _coconut_case_run_0(fetches)))  #384 (line in Coconut source)
        if _coconut.isinstance(perform, AsyncFetch):  #385 (line in Coconut source)
            _coconut_case_run_1 = _coconut.data_fields_tuple(_coconut.fields_of(AsyncFetch)(perform))[0]  #385 (line in Coconut source)
            return AsyncFetch(  #385 (line in Coconut source)
                lambda fetches, inner: _failing(fetches, _coconut_case_run_1(fetches, inner)))  #386 (line in Coconut source)
        if _coconut.isinstance(perform, BackgroundFetch):  #388 (line in Coconut source)
            _coconut_case_run_2 = _coconut.data_fields_tuple(_coconut.fields_of(BackgroundFetch)(perform))[0]  #388 (line in Coconut source)
            return BackgroundFetch(  #388 (line in Coconut source)
                lambda fetches: _failing(fetches, _coconut_case_run_2(fetches)))  #389 (line in Coconut source)


        raise _coconut.NotImplementedError  #382 (line in Coconut source)
else:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    @_coconut_match_params('1 perform', {"perform": 'PerformFetch', "return": 'PerformFetch'})  #382 (line in Coconut source)
    def _catching(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #382 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        if not _coconut_match_check_4:  #384 (line in Coconut source)
            if _coconut_match_args_len == 1:  #384 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SyncFetch if TYPE_CHECKING or _coconut_type(SyncFetch) is _coconut_type else _coconut_checkable(SyncFetch)):  #384 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #384 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #384 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_28[0]  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_4 = True  #384 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #384 (line in Coconut source)
                        _coconut_match_check_4 = None  #384 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_27, SyncFetch, 'SyncFetch', 1, ())  #384 (line in Coconut source)
            if _coconut_match_check_4:  #384 (line in Coconut source)
                run = _coconut_match_set_name_run  #384 (line in Coconut source)

                return _coconut_tail_call_of(SyncFetch)(lambda fetches: _failing(fetches, run(fetches)))  #384 (line in Coconut source)

        if not _coconut_match_check_4:  #385 (line in Coconut source)
            if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, AsyncFetch if TYPE_CHECKING or _coconut_type(AsyncFetch) is _coconut_type else _coconut_checkable(AsyncFetch)):  #385 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #385 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_30[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_4 = True  #385 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #385 (line in Coconut source)
                        _coconut_match_check_4 = None  #385 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_29, AsyncFetch, 'AsyncFetch', 1, ())  #385 (line in Coconut source)
            if _coconut_match_check_4:  #385 (line in Coconut source)
                run = _coconut_match_set_name_run  #385 (line in Coconut source)

                return _coconut_tail_call_of(AsyncFetch)(  #385 (line in Coconut source)
                    lambda fetches, inner: _failing(fetches, run(fetches, inner)))  #386 (line in Coconut source)

        if not _coconut_match_check_4:  #388 (line in Coconut source)
            if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #388 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, BackgroundFetch if TYPE_CHECKING or _coconut_type(BackgroundFetch) is _coconut_type else _coconut_checkable(BackgroundFetch)):  #388 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #388 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #388 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_32[0]  #388 (line in Coconut source)
                        if not _coconut_match_kwargs:  #388 (line in Coconut source)
                            _coconut_match_check_4 = True  #388 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #388 (line in Coconut source)
                        _coconut_match_check_4 = None  #388 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_31, BackgroundFetch, 'BackgroundFetch', 1, ())  #388 (line in Coconut source)
            if _coconut_match_check_4:  #388 (line in Coconut source)
                run = _coconut_match_set_name_run  #388 (line in Coconut source)

                return _coconut_tail_call_of(BackgroundFetch)(  #388 (line in Coconut source)
                    lambda fetches: _failing(fetches, run(fetches)))  #389 (line in Coconut source)



        if not _coconut_match_check_4:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _catching', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #382 (line in Coconut source)




@_coconut_tco  #393 (line in Coconut source)
def _failing(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], io: IO[Unit]) -> IO[Unit]:  #393 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _failAll(fetches, _attempted(io)))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #393 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    def _failAll(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], result: Either[BaseException, T.Any]) -> Unit:  #397 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #399 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #400 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #400 (line in Coconut source)
            return for_each(  #399 (line in Coconut source)
                lambda fetch: unIO(fetch.result.put(Left(exc), nothing)), fetches  #400 (line in Coconut source)
                ) or ()  #401 (line in Coconut source)
        return ()  #402 (line in Coconut source)


# Statistics:


else:  #397 (line in Coconut source)
    @_coconut_match_params('2 fetches, result', {"fetches": '_coconut.typing.Sequence[BlockedFetch[T.Any]]', "result": 'Either[BaseException, T.Any]', "return": 'Unit'})  #397 (line in Coconut source)
    def _failAll(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #397 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #397 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #397 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #397 (line in Coconut source)
        if not _coconut_match_check_5:  #399 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fetches" not in _coconut_match_kwargs):  #399 (line in Coconut source)
                _coconut_match_set_name_fetches = _coconut_match_args[0]  #399 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #399 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #399 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_34[0]  #399 (line in Coconut source)
                        if not _coconut_match_kwargs:  #399 (line in Coconut source)
                            _coconut_match_check_5 = True  #399 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #399 (line in Coconut source)
                        _coconut_match_check_5 = None  #399 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_33, Left, 'Left', 1, ())  #399 (line in Coconut source)
            if _coconut_match_check_5:  #399 (line in Coconut source)
                fetches = _coconut_match_set_name_fetches  #399 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #399 (line in Coconut source)

                return for_each(  #399 (line in Coconut source)
                    lambda fetch: unIO(fetch.result.put(Left(exc), nothing)), fetches  #400 (line in Coconut source)
                    ) or ()  #401 (line in Coconut source)

        if not _coconut_match_check_5:  #402 (line in Coconut source)
            if _coconut_match_args_len == 2:  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_5 = True  #402 (line in Coconut source)
            if _coconut_match_check_5:  #402 (line in Coconut source)

                return ()  #402 (line in Coconut source)






        if not _coconut_match_check_5:  #397 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _failAll', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #397 (line in Coconut source)




@_coconut_tco  #408 (line in Coconut source)
def _withStats(e: Env, batch: BlockedFetches, perform: PerformFetch) -> PerformFetch:  #408 (line in Coconut source)
    source = dataSourceName(batch.source)  #409 (line in Coconut source)
    size = len(batch.fetches)  #410 (line in Coconut source)
    _coconut_case_match_to_5 = perform  #411 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #412 (line in Coconut source)
    if TYPE_CHECKING:  #412 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #412 (line in Coconut source)
        _coconut_match_set_name_run = _coconut.unmatched  #412 (line in Coconut source)
        run = _coconut.unmatched  #412 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, SyncFetch if TYPE_CHECKING or _coconut_type(SyncFetch) is _coconut_type else _coconut_checkable(SyncFetch)):  #412 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_5, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #412 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_match_temp_35[0]  #412 (line in Coconut source)
            _coconut_case_match_check_5 = True  #412 (line in Coconut source)
    if _coconut_case_match_check_5:  #412 (line in Coconut source)
        run = _coconut_match_set_name_run  #412 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #412 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(lambda fetches: IO(lambda: _timed(  #413 (line in Coconut source)
            e,  #414 (line in Coconut source)
            source,  #415 (line in Coconut source)
            size,  #416 (line in Coconut source)
            batch,  #417 (line in Coconut source)
            fetches,  #418 (line in Coconut source)
            lambda watched, _: run(watched),  #419 (line in Coconut source)
            IO(lambda: ()))))  #420 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #422 (line in Coconut source)
        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #422 (line in Coconut source)
            _coconut_match_set_name_run = _coconut.unmatched  #422 (line in Coconut source)
            run = _coconut.unmatched  #422 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, AsyncFetch if TYPE_CHECKING or _coconut_type(AsyncFetch) is _coconut_type else _coconut_checkable(AsyncFetch)):  #422 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_5, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #422 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_36[0]  #422 (line in Coconut source)
                _coconut_case_match_check_5 = True  #422 (line in Coconut source)
        if _coconut_case_match_check_5:  #422 (line in Coconut source)
            run = _coconut_match_set_name_run  #422 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #422 (line in Coconut source)
            return _coconut_tail_call_of(AsyncFetch)(lambda fetches, inner: IO(lambda: _timed(  #423 (line in Coconut source)
                e, source, size, batch, fetches, run, inner)))  #424 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #426 (line in Coconut source)
            _coconut_match_set_name_run = _coconut.unmatched  #426 (line in Coconut source)
            run = _coconut.unmatched  #426 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BackgroundFetch if TYPE_CHECKING or _coconut_type(BackgroundFetch) is _coconut_type else _coconut_checkable(BackgroundFetch)):  #426 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_5, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #426 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37[0]  #426 (line in Coconut source)
                _coconut_case_match_check_5 = True  #426 (line in Coconut source)
        if _coconut_case_match_check_5:  #426 (line in Coconut source)
            run = _coconut_match_set_name_run  #426 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #426 (line in Coconut source)
            return _coconut_tail_call_of(BackgroundFetch)(lambda fetches: IO(  #427 (line in Coconut source)
                lambda: unIO(run(_timingEach(e, source, batch, fetches)))))  #428 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #411 (line in Coconut source)
        if TYPE_CHECKING:  #411 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #411 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch):  #411 (line in Coconut source)
                _coconut.match_already_handled()  #411 (line in Coconut source)
            else:  #411 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #411 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #411 (line in Coconut source)
            assert not _coconut.isinstance(perform, (_coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch))  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withStats)  #408 (line in Coconut source)


def _timed(  #432 (line in Coconut source)
    e: Env,  #433 (line in Coconut source)
    source: str,  #434 (line in Coconut source)
    size: int,  #435 (line in Coconut source)
    batch: BlockedFetches,  #436 (line in Coconut source)
    fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]],  #437 (line in Coconut source)
    run: T.Any,  #438 (line in Coconut source)
    inner: IO[Unit]  #439 (line in Coconut source)
    ) -> Unit:  #440 (line in Coconut source)
    """Fetches some things, noting how long it took, without the time for what else happened meanwhile."""  #441 (line in Coconut source)
    batchId = nextId(e.statsBatchIdRef)  #442 (line in Coconut source)
    failures = newRef((0, 0))  #443 (line in Coconut source)
    otherTime = newRef(0)  #444 (line in Coconut source)
    watched = [  #445 (line in Coconut source)
        BlockedFetch(f.req, ResultVar(  #446 (line in Coconut source)
            _coconut_partial(_counting, e, source, batchId, callId, failures, f)))  #447 (line in Coconut source)
        for f, callId in zip(fetches, batch.callIds)]  #449 (line in Coconut source)
    start = _now()  #451 (line in Coconut source)
    unIO(run(watched, IO(lambda: _timing(inner, otherTime))))  #452 (line in Coconut source)
    _addStats(e, FetchBatch(  #453 (line in Coconut source)
        source, size, start, _now() - start - readRef(otherTime), *readRef(failures),  #454 (line in Coconut source)
        batchId, batch.callIds))  #455 (line in Coconut source)
    return ()  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #432 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def _timing(io: IO[Unit], ref: T.Any) -> Unit:  #460 (line in Coconut source)
    start = _now()  #461 (line in Coconut source)
    unIO(io)  #462 (line in Coconut source)
    return _coconut_tail_call_of(modifyRef)(ref, const(_now() - start))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timing)  #460 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def _counting(  #466 (line in Coconut source)
    e: Env,  #467 (line in Coconut source)
    source: str,  #468 (line in Coconut source)
    batchId: int,  #469 (line in Coconut source)
    callId: CallId,  #470 (line in Coconut source)
    failures: T.Any,  #471 (line in Coconut source)
    fetch: BlockedFetch[T.Any],  #472 (line in Coconut source)
    result: Either[BaseException, T.Any],  #473 (line in Coconut source)
    stats: Maybe[T.Any]  #474 (line in Coconut source)
    ) -> IO[Unit]:  #475 (line in Coconut source)
    standard, ignored = _failureCount(e, fetch.req, result)  #476 (line in Coconut source)
    if TYPE_CHECKING:  #477 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((s + standard, i + ignored)) for [s, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #477 (line in Coconut source)
    else:  #477 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #477 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #477 (line in Coconut source)
            if TYPE_CHECKING:  #477 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #477 (line in Coconut source)
                _coconut_match_set_name_i = _coconut.unmatched  #477 (line in Coconut source)
                s = _coconut.unmatched  #477 (line in Coconut source)
                i = _coconut.unmatched  #477 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #477 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #477 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #477 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, i))', _coconut_match_args, _coconut_match_kwargs)  #477 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_args[0]  #477 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2)):  #477 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, i))', _coconut_match_args, _coconut_match_kwargs)  #477 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_38[0]  #477 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_38[1]  #477 (line in Coconut source)
            if _coconut_match_kwargs:  #477 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((s, i))', _coconut_match_args, _coconut_match_kwargs)  #477 (line in Coconut source)
            s = _coconut_match_set_name_s  #477 (line in Coconut source)
            i = _coconut_match_set_name_i  #477 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #477 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((s, i))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #477 (line in Coconut source)
            return (s + standard, i + ignored)  #477 (line in Coconut source)

    atomicModifyRef(failures, ((lambda _coconut_lambda_arg_0: ([((s + standard, i + ignored)) for [s, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #477 (line in Coconut source)
    _addSourceStats(e, source, batchId, callId, stats)  #478 (line in Coconut source)
    return _coconut_tail_call_of(fetch.result.put)(result, stats)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counting)  #466 (line in Coconut source)


def _timingEach(  #482 (line in Coconut source)
    e: Env,  #483 (line in Coconut source)
    source: str,  #484 (line in Coconut source)
    batch: BlockedFetches,  #485 (line in Coconut source)
    fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]]) -> _coconut.typing.Sequence[BlockedFetch[T.Any]]:  #486 (line in Coconut source)
    """The requests of a batch that's fetched in the background, each with statistics of its own."""  #488 (line in Coconut source)
    batchId = nextId(e.statsBatchIdRef)  #489 (line in Coconut source)
    start = _now()  #490 (line in Coconut source)
    return [  #491 (line in Coconut source)
        BlockedFetch(f.req, ResultVar(_coconut_partial(_timedOne, e, source, batchId, callId, start, f)))  #492 (line in Coconut source)
        for f, callId in zip(fetches, batch.callIds)]  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timingEach)  #482 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _timedOne(  #497 (line in Coconut source)
    e: Env,  #498 (line in Coconut source)
    source: str,  #499 (line in Coconut source)
    batchId: int,  #500 (line in Coconut source)
    callId: CallId,  #501 (line in Coconut source)
    start: Timestamp,  #502 (line in Coconut source)
    fetch: BlockedFetch[T.Any],  #503 (line in Coconut source)
    result: Either[BaseException, T.Any],  #504 (line in Coconut source)
    stats: Maybe[T.Any]  #505 (line in Coconut source)
    ) -> IO[Unit]:  #506 (line in Coconut source)
    _addStats(e, FetchBatch(  #507 (line in Coconut source)
        source, 1, start, _now() - start, *_failureCount(e, fetch.req, result), batchId,  #508 (line in Coconut source)
        [callId,]))  #509 (line in Coconut source)
    _addSourceStats(e, source, batchId, callId, stats)  #511 (line in Coconut source)
    return _coconut_tail_call_of(fetch.result.put)(result, stats)  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timedOne)  #497 (line in Coconut source)


if TYPE_CHECKING:  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    def _addSourceStats(e: Env, source: str, batchId: int, callId: CallId, stats: Maybe[T.Any]) -> Unit:  #515 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #515 (line in Coconut source)
            if _coconut.isinstance(stats, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(stats, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #515 (line in Coconut source)
                pass  #515 (line in Coconut source)
            else:  #515 (line in Coconut source)
                _coconut.match_must_be_total(stats)  #515 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #520 (line in Coconut source)
        if _coconut.isinstance(stats, Just):  #517 (line in Coconut source)
            _coconut_case_stats_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(stats))[0]  #517 (line in Coconut source)
            return _addStats(  #517 (line in Coconut source)
                e, FetchDataSourceStats(callId, source, _coconut_case_stats_0, batchId))  #518 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #520 (line in Coconut source)
        if _coconut.is_instance(stats, _coconut_case_instance_2):  #520 (line in Coconut source)
            return ()  #520 (line in Coconut source)


        # Doing it, starting with what goes on in the background, so that things happen at the same time:


        raise _coconut.NotImplementedError  #515 (line in Coconut source)
else:  #515 (line in Coconut source)
    @_coconut_tco  #515 (line in Coconut source)
    @_coconut_match_params('5 e, source, batchId, callId, stats', {"e": 'Env', "source": 'str', "batchId": 'int', "callId": 'CallId', "stats": 'Maybe[T.Any]', "return": 'Unit'})  #515 (line in Coconut source)
    def _addSourceStats(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #515 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #515 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #515 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #515 (line in Coconut source)
        if not _coconut_match_check_6:  #517 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("e" not in _coconut_match_kwargs) and ("source" not in _coconut_match_kwargs) and ("batchId" not in _coconut_match_kwargs) and ("callId" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #517 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_args[1]  #517 (line in Coconut source)
                _coconut_match_set_name_batchId = _coconut_match_args[2]  #517 (line in Coconut source)
                _coconut_match_set_name_callId = _coconut_match_args[3]  #517 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[4]  #517 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #517 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #517 (line in Coconut source)
                        _coconut_match_set_name_stats = _coconut_match_temp_40[0]  #517 (line in Coconut source)
                        if not _coconut_match_kwargs:  #517 (line in Coconut source)
                            _coconut_match_check_6 = True  #517 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #517 (line in Coconut source)
                        _coconut_match_check_6 = None  #517 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #517 (line in Coconut source)
            if _coconut_match_check_6:  #517 (line in Coconut source)
                e = _coconut_match_set_name_e  #517 (line in Coconut source)
                source = _coconut_match_set_name_source  #517 (line in Coconut source)
                batchId = _coconut_match_set_name_batchId  #517 (line in Coconut source)
                callId = _coconut_match_set_name_callId  #517 (line in Coconut source)
                stats = _coconut_match_set_name_stats  #517 (line in Coconut source)

                return _coconut_tail_call_of(_addStats)(  #517 (line in Coconut source)
                    e, FetchDataSourceStats(callId, source, stats, batchId))  #518 (line in Coconut source)

        if not _coconut_match_check_6:  #520 (line in Coconut source)
            if _coconut_match_args_len == 5:  #520 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[4]  #520 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #520 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #520 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #520 (line in Coconut source)
                        if not _coconut_match_kwargs:  #520 (line in Coconut source)
                            _coconut_match_check_6 = True  #520 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #520 (line in Coconut source)
                        _coconut_match_check_6 = None  #520 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_41, Nothing, 'Nothing', 0, ())  #520 (line in Coconut source)
            if _coconut_match_check_6:  #520 (line in Coconut source)

                return ()  #520 (line in Coconut source)






        if not _coconut_match_check_6:  #515 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _addSourceStats', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #515 (line in Coconut source)




def _scheduleFetches(e: Env, fetches: _coconut.typing.Sequence[_FetchToDo]) -> Unit:  #526 (line in Coconut source)
    if _reports(e, ReportOutgoneFetches()):  #527 (line in Coconut source)
        for_each(  #528 (line in Coconut source)
            lambda f: atomicModifyRef(  #529 (line in Coconut source)
                e.submittedReqsRef, _coconut_partial(addToCountMap, f.batch.source, len(f.batch.fetches))),  #530 (line in Coconut source)
            fetches)  #532 (line in Coconut source)
    if e.flags.trace >= 1:  #534 (line in Coconut source)
        print("Batch data fetch round: " + ", ".join(  #535 (line in Coconut source)
            [f"{len(f.batch.fetches)} {dataSourceName(f.batch.source)} {_kind(f.perform)}"  #536 (line in Coconut source)
            for f in fetches]))  #537 (line in Coconut source)
    for_each(  #539 (line in Coconut source)
        lambda f: unIO(f.perform.run(f.batch.fetches)),  #540 (line in Coconut source)
        [f for f in fetches if (isinstance)(f.perform, BackgroundFetch)])  #541 (line in Coconut source)
    unIO(reduce(  #543 (line in Coconut source)
        lambda inner, f: T.cast(T.Any, f.perform).run(f.batch.fetches, inner),  #544 (line in Coconut source)
        [f for f in reversed(fetches) if (isinstance)(f.perform, AsyncFetch)],  #545 (line in Coconut source)
        IO(lambda: for_each(  #546 (line in Coconut source)
            lambda f: unIO(f.perform.run(f.batch.fetches)),  #547 (line in Coconut source)
            [f for f in fetches if (isinstance)(f.perform, SyncFetch)]) or ())))  #548 (line in Coconut source)
    return ()  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scheduleFetches)  #526 (line in Coconut source)


if TYPE_CHECKING:  #554 (line in Coconut source)
    def _kind(perform: PerformFetch) -> str:  #554 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #554 (line in Coconut source)
            if _coconut.isinstance(perform, _coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch):  #554 (line in Coconut source)
                pass  #554 (line in Coconut source)
            else:  #554 (line in Coconut source)
                _coconut.match_must_be_total(perform)  #554 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #556 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #557 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #558 (line in Coconut source)
        if _coconut.isinstance(perform, SyncFetch):  #556 (line in Coconut source)
            return "sync"  #556 (line in Coconut source)
        if _coconut.isinstance(perform, AsyncFetch):  #557 (line in Coconut source)
            return "async"  #557 (line in Coconut source)
        if _coconut.isinstance(perform, BackgroundFetch):  #558 (line in Coconut source)
            return "background"  #558 (line in Coconut source)


        raise _coconut.NotImplementedError  #554 (line in Coconut source)
else:  #554 (line in Coconut source)
    @_coconut_match_params('1 perform', {"perform": 'PerformFetch', "return": 'str'})  #554 (line in Coconut source)
    def _kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #554 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #554 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #554 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #554 (line in Coconut source)
        if not _coconut_match_check_7:  #556 (line in Coconut source)
            if _coconut_match_args_len == 1:  #556 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, SyncFetch if TYPE_CHECKING or _coconut_type(SyncFetch) is _coconut_type else _coconut_checkable(SyncFetch)):  #556 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #556 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #556 (line in Coconut source)
                        if not _coconut_match_kwargs:  #556 (line in Coconut source)
                            _coconut_match_check_7 = True  #556 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #556 (line in Coconut source)
                        _coconut_match_check_7 = None  #556 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_43, SyncFetch, 'SyncFetch', 1, ())  #556 (line in Coconut source)
            if _coconut_match_check_7:  #556 (line in Coconut source)

                return "sync"  #556 (line in Coconut source)

        if not _coconut_match_check_7:  #557 (line in Coconut source)
            if _coconut_match_args_len == 1:  #557 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #557 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, AsyncFetch if TYPE_CHECKING or _coconut_type(AsyncFetch) is _coconut_type else _coconut_checkable(AsyncFetch)):  #557 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #557 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #557 (line in Coconut source)
                        if not _coconut_match_kwargs:  #557 (line in Coconut source)
                            _coconut_match_check_7 = True  #557 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #557 (line in Coconut source)
                        _coconut_match_check_7 = None  #557 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_45, AsyncFetch, 'AsyncFetch', 1, ())  #557 (line in Coconut source)
            if _coconut_match_check_7:  #557 (line in Coconut source)

                return "async"  #557 (line in Coconut source)

        if not _coconut_match_check_7:  #558 (line in Coconut source)
            if _coconut_match_args_len == 1:  #558 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #558 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, BackgroundFetch if TYPE_CHECKING or _coconut_type(BackgroundFetch) is _coconut_type else _coconut_checkable(BackgroundFetch)):  #558 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #558 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #558 (line in Coconut source)
                        if not _coconut_match_kwargs:  #558 (line in Coconut source)
                            _coconut_match_check_7 = True  #558 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #558 (line in Coconut source)
                        _coconut_match_check_7 = None  #558 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_47, BackgroundFetch, 'BackgroundFetch', 1, ())  #558 (line in Coconut source)
            if _coconut_match_check_7:  #558 (line in Coconut source)

                return "background"  #558 (line in Coconut source)



        if not _coconut_match_check_7:  #554 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #554 (line in Coconut source)




__all__ = [  #561 (line in Coconut source)
    "dataFetch",  #562 (line in Coconut source)
    "dataFetchWithShow",  #563 (line in Coconut source)
    "uncachedRequest",  #564 (line in Coconut source)
    "cacheResult",  #565 (line in Coconut source)
    "cacheResultWithShow",  #566 (line in Coconut source)
    "cacheRequest",  #567 (line in Coconut source)
    "dupableCacheRequest",  #568 (line in Coconut source)
    "performRequestStore",  #569 (line in Coconut source)
    "performFetches"]  #570 (line in Coconut source)
