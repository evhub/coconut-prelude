#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x567fe4e6

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)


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
def _completed(e: Env, ivar: IVar[T.Any], result: ResultVal[T.Any]) -> Unit:  #94 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(  #94 (line in Coconut source)
        modifyTVar(e.completions, lambda rest: (CompleteReq(result, ivar), rest))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_completed)  #94 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def dataFetch(req: DataSource[_coconut_typevar_A_0]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_0]:  #99 (line in Coconut source)
    """
    dataFetch :: (DataSource u r, Request r a) => r a -> GenHaxl u w a
    -- the result of a request, which is only fetched the first time, and
    --  together with all of the others that can be made at the same time
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(dataFetchWithShow)((show, show), req)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFetch)  #99 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def dataFetchWithShow(  #108 (line in Coconut source)
    shows: (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], str], _coconut.typing.Callable[[T.Any], str]]), req: DataSource[_coconut_typevar_A_1]  #109 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_1]:  #110 (line in Coconut source)
    """
    dataFetchWithShow
        :: (DataSource u r, Eq (r a), Hashable (r a), Typeable (r a))
        => ShowReq r a -> r a -> GenHaxl u w a
    -- dataFetch, given functions for showing the request and its result
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _fetching(e, req, *shows))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataFetchWithShow)  #108 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _fetching(  #120 (line in Coconut source)
    e: Env,  #121 (line in Coconut source)
    req: T.Any,  #122 (line in Coconut source)
    showReq: _coconut.typing.Callable[[T.Any], str],  #123 (line in Coconut source)
    showRes: _coconut.typing.Callable[[T.Any], str]  #124 (line in Coconut source)
    ) -> Result:  #125 (line in Coconut source)
    item: DataCacheItem = found(req, e.dataCache)  #126 (line in Coconut source)
    if item is None:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_fetchingNew)(e, req, CacheEntry(  #128 (line in Coconut source)
            req, showReq, showRes, DataCacheItem(IVar(), nextCallId(e))))  #129 (line in Coconut source)
    addProfileFetch(e, item.callId, True)  #131 (line in Coconut source)
    _coconut_case_match_to_0 = item.ivar.contents  #132 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
    if TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #133 (line in Coconut source)
        _coconut_match_set_name_result = _coconut_sentinel  #133 (line in Coconut source)
        result = _coconut_sentinel  #133 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, IVarFull):  #133 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, IVarFull, 'IVarFull', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #133 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_0[0]  #133 (line in Coconut source)
            _coconut_case_match_check_0 = True  #133 (line in Coconut source)
    if _coconut_case_match_check_0:  #133 (line in Coconut source)
        result = _coconut_match_set_name_result  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
        if e.flags.trace >= 3:  #134 (line in Coconut source)
            print(  #135 (line in Coconut source)
                ("Cached error: " if (isinstance)(result, (ThrowHaxl, ThrowIO))  #136 (line in Coconut source)
                 else "Cached request: ") + showReq(req))  #137 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, result)  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #140 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, IVarEmpty):  #140 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, IVarEmpty, 'IVarEmpty', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #140 (line in Coconut source)
                _coconut_case_match_check_0 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
            return _coconut_tail_call_of(Blocked)(item.ivar, getIVar(item.ivar))  #141 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty):  #132 (line in Coconut source)
                _coconut.match_already_handled()  #132 (line in Coconut source)
            else:  #132 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #132 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #132 (line in Coconut source)
            try: assert not _coconut.isinstance(item.ivar.contents, (_coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty))  #132 (line in Coconut source)
            finally: pass  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetching)  #120 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def _fetchingNew(e: Env, req: T.Any, entry: CacheEntry) -> Result:  #144 (line in Coconut source)
    ivar, callId = entry.item  #145 (line in Coconut source)
    _put(e.dataCache, entry)  #146 (line in Coconut source)
    if _reports(e, ReportFetchStack()):  #147 (line in Coconut source)
        _addStats(e, FetchCall(  #148 (line in Coconut source)
            entry.showReq(req), list(e.profCurrent.profLabelStack), callId))  #149 (line in Coconut source)
    addProfileFetch(e, callId, False)  #151 (line in Coconut source)
    _coconut_case_match_to_1 = _fallback(e, req)  #152 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #153 (line in Coconut source)
        _coconut_match_set_name_result = _coconut_sentinel  #153 (line in Coconut source)
        result = _coconut_sentinel  #153 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #153 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #153 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_2[0]  #153 (line in Coconut source)
            _coconut_case_match_check_1 = True  #153 (line in Coconut source)
    if _coconut_case_match_check_1:  #153 (line in Coconut source)
        result = _coconut_match_set_name_result  #153 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #153 (line in Coconut source)
        _completed(e, ivar, result)  #154 (line in Coconut source)
        if _reports(e, ReportFetchStats()):  #155 (line in Coconut source)
            _addFallbackStats(e, callId, req, result)  #156 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #157 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #157 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #157 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #157 (line in Coconut source)
                _coconut_case_match_check_1 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
            _submit(e, req, ivar, callId)  #158 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #152 (line in Coconut source)
                _coconut.match_already_handled()  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #152 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #152 (line in Coconut source)

    return _coconut_tail_call_of(Blocked)(ivar, getIVar(ivar))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fetchingNew)  #144 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _submit(e: Env, req: T.Any, ivar: IVar[T.Any], callId: CallId) -> Unit:  #162 (line in Coconut source)
    source = sourceOf(type(req))  #163 (line in Coconut source)
    fetch = BlockedFetch(req, _resultVar(e, ivar, source))  #164 (line in Coconut source)
    _coconut_case_match_to_2 = source.__schedulerHint__(stateGet(source, e.states), e.userEnv)  #165 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #166 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, SubmitImmediately):  #166 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, SubmitImmediately, 'SubmitImmediately', 0)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #166 (line in Coconut source)
            _coconut_case_match_check_2 = True  #166 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #166 (line in Coconut source)
        return _coconut_tail_call_of(performFetches)(e, [BlockedFetches(source, [fetch,], [callId,]),])  #167 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #168 (line in Coconut source)
        return _coconut_tail_call_of(modifyRef)(e.reqStoreRef, _coconut_partial(addRequest, fetch, callId))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_submit)  #162 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _lookedUp(fallback: Maybe[DataCacheLookup], req: T.Any) -> Maybe[ResultVal[T.Any]]:  #172 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #172 (line in Coconut source)
            if _coconut.isinstance(fallback, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #172 (line in Coconut source)
                pass  #172 (line in Coconut source)
            elif _coconut.isinstance(fallback, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #172 (line in Coconut source)
                _coconut.match_unhandled(fallback)  #172 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(fallback)[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(DataCacheLookup, 1)[0] or DataCacheLookup):  #172 (line in Coconut source)
                    pass  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #172 (line in Coconut source)
            else:  #172 (line in Coconut source)
                _coconut.match_must_be_total(fallback)  #172 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DataCacheLookup, 'DataCacheLookup', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut.isinstance(fallback, Just) and _coconut.bool():  #174 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Just)(fallback)[0]  #174 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, DataCacheLookup)  #174 (line in Coconut source)
            look = _coconut.fields_of(DataCacheLookup)(_coconut_case_item_0)[0]  #174 (line in Coconut source)
            return unIO(look(req))  #174 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #175 (line in Coconut source)
        if _coconut.is_instance(fallback, _coconut_case_instance_0):  #175 (line in Coconut source)
            return nothing  #175 (line in Coconut source)


        raise _coconut.NotImplementedError  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('1 fallback, req', {"fallback": 'Maybe[DataCacheLookup]', "req": 'T.Any', "return": 'Maybe[ResultVal[T.Any]]'})  #173 (line in Coconut source)
    def _lookedUp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #172 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Just):  #174 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_6  #174 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #174 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #174 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, DataCacheLookup):  #174 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, DataCacheLookup, 'DataCacheLookup', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #174 (line in Coconut source)
                                _coconut_match_set_name_look = _coconut_match_temp_9[0]  #174 (line in Coconut source)
                                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                    _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                look = _coconut_match_set_name_look  #174 (line in Coconut source)
                req = _coconut_match_set_name_req  #174 (line in Coconut source)

                return _coconut_tail_call_of(unIO)(look(req))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            if _coconut_match_args_len == 2:  #175 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing):  #175 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)

                return nothing  #175 (line in Coconut source)



        if _coconut_match_check_0 is False:  #172 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lookedUp:', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)




@_coconut_tco  #178 (line in Coconut source)
def _fallback(e: Env, req: T.Any) -> Maybe[ResultVal[T.Any]]:  #178 (line in Coconut source)
    return _coconut_tail_call_of(_lookedUp)(  #178 (line in Coconut source)
        e.dataCacheFetchFallback, req)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fallback)  #178 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _addFallbackStats(  #183 (line in Coconut source)
    e: Env,  #184 (line in Coconut source)
    callId: CallId,  #185 (line in Coconut source)
    req: T.Any,  #186 (line in Coconut source)
    result: ResultVal[T.Any]  #187 (line in Coconut source)
    ) -> Unit:  #188 (line in Coconut source)
    _coconut_where_failures_0 = _failuresOf(e, req, result)  #193 (line in Coconut source)


    return _coconut_tail_call_of(_addStats)(e, FetchBatch(  #189 (line in Coconut source)
        dataSourceName(sourceOf(type(req))), 1, _now(), 0, *_coconut_where_failures_0,  #190 (line in Coconut source)
        nextId(e.statsBatchIdRef), [callId,]))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addFallbackStats)  #183 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _failuresOf(e: Env, req: T.Any, result: ResultVal[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #196 (line in Coconut source)
        """How many failures a result is, and how many ignored ones."""  #196 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, ThrowHaxl, 'ThrowHaxl', 2)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ThrowIO, 'ThrowIO', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if _coconut.isinstance(result, ThrowHaxl):  #199 (line in Coconut source)
            _coconut_case_exc_0 = _coconut.fields_of(ThrowHaxl)(result)[0]  #199 (line in Coconut source)
            return _failureCount(e, req, Left(_coconut_case_exc_0))  #199 (line in Coconut source)
        if _coconut.isinstance(result, ThrowIO):  #200 (line in Coconut source)
            _coconut_case_exc_1 = _coconut.fields_of(ThrowIO)(result)[0]  #200 (line in Coconut source)
            return _failureCount(e, req, Left(_coconut_case_exc_1))  #200 (line in Coconut source)
        return (0, 0)  #201 (line in Coconut source)


else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('3 e, req, result', {"e": 'Env', "req": 'T.Any', "result": 'ResultVal[T.Any]', "return": '(_coconut.typing.Tuple[int, int])'})  #197 (line in Coconut source)
    def _failuresOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """How many failures a result is, and how many ignored ones."""  #196 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        if not _coconut_match_check_1:  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("e" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #199 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ThrowHaxl):  #199 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ThrowHaxl, 'ThrowHaxl', 2)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_13[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_1 = True  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                e = _coconut_match_set_name_e  #199 (line in Coconut source)
                req = _coconut_match_set_name_req  #199 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #199 (line in Coconut source)

                return _coconut_tail_call_of(_failureCount)(e, req, Left(exc))  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("e" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #200 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ThrowIO):  #200 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ThrowIO, 'ThrowIO', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_15[0]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                e = _coconut_match_set_name_e  #200 (line in Coconut source)
                req = _coconut_match_set_name_req  #200 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #200 (line in Coconut source)

                return _coconut_tail_call_of(_failureCount)(e, req, Left(exc))  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #201 (line in Coconut source)
            if _coconut_match_args_len == 3:  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_1 = True  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)

                return (0, 0)  #201 (line in Coconut source)



        if _coconut_match_check_1 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _failuresOf:', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




if TYPE_CHECKING:  #204 (line in Coconut source)
    def _failureCount(e: Env, req: T.Any, result: Either[BaseException, T.Any]) -> (_coconut.typing.Tuple[int, int]):  #204 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #206 (line in Coconut source)
            exc = _coconut.fields_of(Left)(result)[0]  #206 (line in Coconut source)
            return (  #208 (line in Coconut source)
                (0, 1)  #207 (line in Coconut source)
                if type(req).__classifyFailure__(e.userEnv, req, exc) == IgnoredForStatsFailure()  #208 (line in Coconut source)
                else (1, 0))  #209 (line in Coconut source)
        return (0, 0)  #211 (line in Coconut source)


else:  #204 (line in Coconut source)
    @_coconut_match_params('3 e, req, result', {"e": 'Env', "req": 'T.Any', "result": 'Either[BaseException, T.Any]', "return": '(_coconut.typing.Tuple[int, int])'})  #204 (line in Coconut source)
    def _failureCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        if not _coconut_match_check_2:  #206 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("e" not in _coconut_match_kwargs) and ("req" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_args[1]  #206 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Left):  #206 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Left, 'Left', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_17[0]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_2 = True  #206 (line in Coconut source)
            if _coconut_match_check_2:  #206 (line in Coconut source)
                e = _coconut_match_set_name_e  #206 (line in Coconut source)
                req = _coconut_match_set_name_req  #206 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #206 (line in Coconut source)

                return (  #208 (line in Coconut source)
                    (0, 1)  #207 (line in Coconut source)
                    if type(req).__classifyFailure__(e.userEnv, req, exc) == IgnoredForStatsFailure()  #208 (line in Coconut source)
                    else (1, 0))  #209 (line in Coconut source)

        if not _coconut_match_check_2:  #211 (line in Coconut source)
            if _coconut_match_args_len == 3:  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_2 = True  #211 (line in Coconut source)
            if _coconut_match_check_2:  #211 (line in Coconut source)

                return (0, 0)  #211 (line in Coconut source)



        if _coconut_match_check_2 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _failureCount:', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def uncachedRequest(req: DataSource[_coconut_typevar_A_2]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_2]:  #214 (line in Coconut source)
    """
    uncachedRequest :: (DataSource u r, Request r a) => r a -> GenHaxl u w a
    -- a request that is really made every time, such as one that changes something
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: dataFetch(req) if e.flags.recording else _uncached(e, req))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncachedRequest)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _uncached(e: Env, req: T.Any) -> Result:  #222 (line in Coconut source)
    ivar: IVar[T.Any] = IVar()  #223 (line in Coconut source)
    fetch = BlockedFetch(req, _resultVar(e, ivar, sourceOf(type(req))))  #224 (line in Coconut source)
    modifyRef(e.reqStoreRef, _coconut_partial(addRequest, fetch, nextCallId(e)))  #225 (line in Coconut source)
    return _coconut_tail_call_of(Blocked)(ivar, getIVar(ivar))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncached)  #222 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def cacheResult(req: T.Any, io: IO[_coconut_typevar_A_3]) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_3]:  #229 (line in Coconut source)
    """
    cacheResult :: Request r a => r a -> IO a -> GenHaxl u w a
    -- does something in IO, and remembers its result as the request's. That
    --  happens immediately, so it had better not take long
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(cacheResultWithShow)((show, show), req, io)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheResult)  #229 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def cacheResultWithShow(  #238 (line in Coconut source)
    shows: (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], str], _coconut.typing.Callable[[T.Any], str]]), req: T.Any, io: IO[_coconut_typevar_A_4]  #239 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, _coconut_typevar_A_4]:  #240 (line in Coconut source)
    """
    cacheResultWithShow
        :: (Eq (r a), Hashable (r a), Typeable (r a))
        => ShowReq r a -> r a -> IO a -> GenHaxl u w a
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _cachingResult(e, shows, req, io))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheResultWithShow)  #238 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _cachingResult(  #249 (line in Coconut source)
    e: Env, shows: (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], str], _coconut.typing.Callable[[T.Any], str]]), req: T.Any, io: IO[T.Any]  #250 (line in Coconut source)
    ) -> Result:  #251 (line in Coconut source)
    item: DataCacheItem = found(req, e.dataCache)  #252 (line in Coconut source)
    if item is None:  #253 (line in Coconut source)
        result: ResultVal[T.Any] = _orElse(  #254 (line in Coconut source)
            _fallback(e, req), lambda: eitherToResultThrowIO(_attempted(io)))  #255 (line in Coconut source)
        _put(e.dataCache, CacheEntry(  #257 (line in Coconut source)
            req, *shows, DataCacheItem(IVar(IVarFull(result)), nextCallId(e))))  #258 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, result)  #260 (line in Coconut source)
    _coconut_case_match_to_3 = item.ivar.contents  #261 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #262 (line in Coconut source)
    if TYPE_CHECKING:  #262 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #262 (line in Coconut source)
        _coconut_match_set_name_known = _coconut_sentinel  #262 (line in Coconut source)
        known = _coconut_sentinel  #262 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, IVarFull):  #262 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, IVarFull, 'IVarFull', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #262 (line in Coconut source)
            _coconut_match_set_name_known = _coconut_match_temp_18[0]  #262 (line in Coconut source)
            _coconut_case_match_check_3 = True  #262 (line in Coconut source)
    if _coconut_case_match_check_3:  #262 (line in Coconut source)
        known = _coconut_match_set_name_known  #262 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #262 (line in Coconut source)
        return _coconut_tail_call_of(done)(e, known)  #263 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #264 (line in Coconut source)
        if TYPE_CHECKING:  #264 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #264 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, IVarEmpty):  #264 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, IVarEmpty, 'IVarEmpty', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #264 (line in Coconut source)
                _coconut_case_match_check_3 = True  #264 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #264 (line in Coconut source)
            return _coconut_tail_call_of(raising)(e, DataSourceError(  #265 (line in Coconut source)
                shows[0](  #266 (line in Coconut source)
                    req  #267 (line in Coconut source)
                ) + " has a corrupted cache value: these requests are meant to"  #268 (line in Coconut source)
                + " return immediately without an intermediate value. Either"  #269 (line in Coconut source)
                + " the cache was updated incorrectly, or you're calling"  #270 (line in Coconut source)
                + " cacheResult on a query that involves a blocking fetch."))  #271 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #261 (line in Coconut source)
        if TYPE_CHECKING:  #261 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #261 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty):  #261 (line in Coconut source)
                _coconut.match_already_handled()  #261 (line in Coconut source)
            else:  #261 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #261 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #261 (line in Coconut source)
            try: assert not _coconut.isinstance(item.ivar.contents, (_coconut.unhandled_data_type(IVarFull, 1)[0] or IVarFull, _coconut.unhandled_data_type(IVarEmpty, 1)[0] or IVarEmpty))  #261 (line in Coconut source)
            finally: pass  #261 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cachingResult)  #249 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    def _orElse(x: Maybe[_coconut_typevar_A_5], default: _coconut.typing.Callable[[], _coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #275 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #275 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #275 (line in Coconut source)
                pass  #275 (line in Coconut source)
            else:  #275 (line in Coconut source)
                _coconut.match_must_be_total(x)  #275 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #277 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Just)(x)[0]  #277 (line in Coconut source)
            return _coconut_case_x_0  #277 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #278 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #278 (line in Coconut source)
            return default()  #278 (line in Coconut source)


        raise _coconut.NotImplementedError  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    @_coconut_match_params('1 x, default')  #276 (line in Coconut source)
    def _orElse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not _coconut_match_check_3:  #277 (line in Coconut source)
            if _coconut_match_args_len == 2:  #277 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just):  #277 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_3 = True  #277 (line in Coconut source)
            if _coconut_match_check_3:  #277 (line in Coconut source)
                x = _coconut_match_set_name_x  #277 (line in Coconut source)

                return x  #277 (line in Coconut source)

        if not _coconut_match_check_3:  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Nothing):  #278 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_23  #278 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_3 = True  #278 (line in Coconut source)
            if _coconut_match_check_3:  #278 (line in Coconut source)
                default = _coconut_match_set_name_default  #278 (line in Coconut source)

                return _coconut_tail_call_of(default)()  #278 (line in Coconut source)



        if _coconut_match_check_3 is False:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _orElse[A]:', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)




@_coconut_tco  #281 (line in Coconut source)
def cacheRequest(  #281 (line in Coconut source)
    req: T.Any,  #282 (line in Coconut source)
    result: Either[BaseException, T.Any]  #283 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, Unit]:  #284 (line in Coconut source)
    """
    cacheRequest :: Request req a => req a -> Either SomeException a -> GenHaxl u w ()
    -- says what a request results in, before it's made: Right(x), or except_(exc)
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(  #289 (line in Coconut source)
        lambda e: _caching(e, req, result) if found(req, e.dataCache) is None  #290 (line in Coconut source)
        else raising(  #291 (line in Coconut source)
            e, DataSourceError("cacheRequest: request is already in the cache")))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cacheRequest)  #281 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def dupableCacheRequest(  #297 (line in Coconut source)
    req: T.Any,  #298 (line in Coconut source)
    result: Either[BaseException, T.Any]  #299 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, Unit]:  #300 (line in Coconut source)
    """
    dupableCacheRequest :: Request req a => req a -> Either SomeException a -> GenHaxl u w ()
    -- cacheRequest, which can also replace what a request resulted in
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(GenHaxl)(lambda e: _caching(e, req, result))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupableCacheRequest)  #297 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _caching(e: Env, req: T.Any, result: Either[BaseException, T.Any]) -> Result:  #308 (line in Coconut source)
    return _coconut_tail_call_of(Done)(  #308 (line in Coconut source)
        _put(e.dataCache, CacheEntry(  #309 (line in Coconut source)
            req, show, show,  #310 (line in Coconut source)
            DataCacheItem(IVar(IVarFull(eitherToResult(result))), nextCallId(e)))))  #311 (line in Coconut source)


# Fetching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caching)  #308 (line in Coconut source)


class _FetchToDo(_coconut.typing.NamedTuple("_FetchToDo", [("batch", 'BlockedFetches'), ("perform", 'PerformFetch')])):  #319 (line in Coconut source)
    """Some requests to the same data source, and how it will fetch them."""  #320 (line in Coconut source)


    __slots__ = ()  #319 (line in Coconut source)
    _coconut_is_data = True  #319 (line in Coconut source)
    __match_args__ = ('batch', 'perform')  #319 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #319 (line in Coconut source)
    def __eq__(self, other):  #319 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #319 (line in Coconut source)
    def __hash__(self):  #319 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #319 (line in Coconut source)
        batch: BlockedFetches  #319 (line in Coconut source)
        perform: PerformFetch  #319 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #319 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #319 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #319 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #319 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #319 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (batch, perform,) = _coconut.data_field_getters(2)  #319 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #319 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('batch', 'perform'))  #319 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def performRequestStore(e: Env, store: RequestStore) -> Unit:  #323 (line in Coconut source)
    """
    performRequestStore :: Env u w -> RequestStore u -> IO ()
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(performFetches)(e, contents(store))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performRequestStore)  #323 (line in Coconut source)


def performFetches(e: Env, batches: _coconut.typing.Sequence[BlockedFetches]) -> Unit:  #330 (line in Coconut source)
    """
    performFetches :: Env u w -> [BlockedFetches u] -> IO ()
    -- asks each data source for a batch of requests
    """  #334 (line in Coconut source)
    start = _now()  #335 (line in Coconut source)
    if e.flags.trace >= 3:  #336 (line in Coconut source)
        for_each(lambda f: print(show(f.req)), [f for b in batches for f in b.fetches])  #337 (line in Coconut source)
    _scheduleFetches(e, [_FetchToDo(b, _howToFetch(e, b)) for b in batches])  #338 (line in Coconut source)
    if e.flags.trace >= 1:  #339 (line in Coconut source)
        print(f"Batch data fetch done ({(_now() - start) / 1000000:.4f}s)")  #340 (line in Coconut source)
    return ()  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performFetches)  #330 (line in Coconut source)


def for_each(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #344 (line in Coconut source)
    """Calls a function that does something with each of some values."""  #345 (line in Coconut source)
    return consume(map(func, xs))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_each)  #344 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _howToFetch(e: Env, batch: BlockedFetches) -> PerformFetch:  #349 (line in Coconut source)
    _coconut_case_match_to_4 = stateGet(batch.source, e.states)  #350 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #351 (line in Coconut source)
        _coconut_match_set_name_state = _coconut_sentinel  #351 (line in Coconut source)
        state = _coconut_sentinel  #351 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #351 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #351 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_match_temp_25[0]  #351 (line in Coconut source)
            _coconut_case_match_check_4 = True  #351 (line in Coconut source)
    if _coconut_case_match_check_4:  #351 (line in Coconut source)
        state = _coconut_match_set_name_state  #351 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #351 (line in Coconut source)
        perform = (_catching)(batch.source.__fetch__(state, e.flags, e.userEnv))  #352 (line in Coconut source)
        if _reports(e, ReportFetchStats()):  #355 (line in Coconut source)
            return _coconut_tail_call_of(_withStats)(e, batch, perform)  #354 (line in Coconut source)
        return perform  #355 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #358 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #358 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #358 (line in Coconut source)
                _coconut_case_match_check_4 = True  #358 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #358 (line in Coconut source)
            return _coconut_tail_call_of(SyncFetch)(lambda fetches: IO(lambda: for_each(  #359 (line in Coconut source)
                lambda fetch: unIO(setError(_notInitialized, fetch)), fetches  #360 (line in Coconut source)
                ) or ()))  #361 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #350 (line in Coconut source)
        if TYPE_CHECKING:  #350 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #350 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #350 (line in Coconut source)
                _coconut.match_already_handled()  #350 (line in Coconut source)
            else:  #350 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #350 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #350 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_howToFetch)  #349 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _notInitialized(req: T.Any) -> DataSourceError:  #364 (line in Coconut source)
    return _coconut_tail_call_of(DataSourceError)(  #364 (line in Coconut source)
        f"data source not initialized: {dataSourceName(sourceOf(type(req)))}: {show(req)}")  #365 (line in Coconut source)


# A data source shouldn't throw exceptions, but if it does, all of its requests fail:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notInitialized)  #364 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _catching(perform: PerformFetch) -> PerformFetch:  #372 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #372 (line in Coconut source)
            if _coconut.isinstance(perform, _coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch):  #372 (line in Coconut source)
                pass  #372 (line in Coconut source)
            else:  #372 (line in Coconut source)
                _coconut.match_must_be_total(perform)  #372 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        if _coconut.isinstance(perform, SyncFetch):  #374 (line in Coconut source)
            _coconut_case_run_0 = _coconut.fields_of(SyncFetch)(perform)[0]  #374 (line in Coconut source)
            return SyncFetch(lambda fetches: _failing(fetches, _coconut_case_run_0(fetches)))  #374 (line in Coconut source)
        if _coconut.isinstance(perform, AsyncFetch):  #375 (line in Coconut source)
            _coconut_case_run_1 = _coconut.fields_of(AsyncFetch)(perform)[0]  #375 (line in Coconut source)
            return AsyncFetch(  #375 (line in Coconut source)
                lambda fetches, inner: _failing(fetches, _coconut_case_run_1(fetches, inner)))  #376 (line in Coconut source)
        if _coconut.isinstance(perform, BackgroundFetch):  #378 (line in Coconut source)
            _coconut_case_run_2 = _coconut.fields_of(BackgroundFetch)(perform)[0]  #378 (line in Coconut source)
            return BackgroundFetch(  #378 (line in Coconut source)
                lambda fetches: _failing(fetches, _coconut_case_run_2(fetches)))  #379 (line in Coconut source)


        raise _coconut.NotImplementedError  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('1 perform', {"perform": 'PerformFetch', "return": 'PerformFetch'})  #373 (line in Coconut source)
    def _catching(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_4:  #374 (line in Coconut source)
            if _coconut_match_args_len == 1:  #374 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #374 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, SyncFetch):  #374 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #374 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #374 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_28[0]  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_4 = True  #374 (line in Coconut source)
            if _coconut_match_check_4:  #374 (line in Coconut source)
                run = _coconut_match_set_name_run  #374 (line in Coconut source)

                return _coconut_tail_call_of(SyncFetch)(lambda fetches: _failing(fetches, run(fetches)))  #374 (line in Coconut source)

        if not _coconut_match_check_4:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, AsyncFetch):  #375 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #375 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #375 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_30[0]  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_4 = True  #375 (line in Coconut source)
            if _coconut_match_check_4:  #375 (line in Coconut source)
                run = _coconut_match_set_name_run  #375 (line in Coconut source)

                return _coconut_tail_call_of(AsyncFetch)(  #375 (line in Coconut source)
                    lambda fetches, inner: _failing(fetches, run(fetches, inner)))  #376 (line in Coconut source)

        if not _coconut_match_check_4:  #378 (line in Coconut source)
            if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #378 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, BackgroundFetch):  #378 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #378 (line in Coconut source)
                        _coconut_match_set_name_run = _coconut_match_temp_32[0]  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_4 = True  #378 (line in Coconut source)
            if _coconut_match_check_4:  #378 (line in Coconut source)
                run = _coconut_match_set_name_run  #378 (line in Coconut source)

                return _coconut_tail_call_of(BackgroundFetch)(  #378 (line in Coconut source)
                    lambda fetches: _failing(fetches, run(fetches)))  #379 (line in Coconut source)



        if _coconut_match_check_4 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _catching:', _coconut_match_args, _coconut_match_kwargs)  #372 (line in Coconut source)




@_coconut_tco  #383 (line in Coconut source)
def _failing(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], io: IO[Unit]) -> IO[Unit]:  #383 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _failAll(fetches, _attempted(io)))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #383 (line in Coconut source)


if TYPE_CHECKING:  #387 (line in Coconut source)
    def _failAll(fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]], result: Either[BaseException, T.Any]) -> Unit:  #387 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #389 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #390 (line in Coconut source)
            exc = _coconut.fields_of(Left)(result)[0]  #390 (line in Coconut source)
            return for_each(  #389 (line in Coconut source)
                lambda fetch: unIO(fetch.result.put(Left(exc), nothing)), fetches  #390 (line in Coconut source)
                ) or ()  #391 (line in Coconut source)
        return ()  #392 (line in Coconut source)


# Statistics:


else:  #387 (line in Coconut source)
    @_coconut_match_params('2 fetches, result', {"fetches": '_coconut.typing.Sequence[BlockedFetch[T.Any]]', "result": 'Either[BaseException, T.Any]', "return": 'Unit'})  #387 (line in Coconut source)
    def _failAll(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #387 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #387 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #387 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #387 (line in Coconut source)
        if not _coconut_match_check_5:  #389 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("fetches" not in _coconut_match_kwargs):  #389 (line in Coconut source)
                _coconut_match_set_name_fetches = _coconut_match_args[0]  #389 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left):  #389 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #389 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #389 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_34[0]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_5 = True  #389 (line in Coconut source)
            if _coconut_match_check_5:  #389 (line in Coconut source)
                fetches = _coconut_match_set_name_fetches  #389 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #389 (line in Coconut source)

                return for_each(  #389 (line in Coconut source)
                    lambda fetch: unIO(fetch.result.put(Left(exc), nothing)), fetches  #390 (line in Coconut source)
                    ) or ()  #391 (line in Coconut source)

        if not _coconut_match_check_5:  #392 (line in Coconut source)
            if _coconut_match_args_len == 2:  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_5 = True  #392 (line in Coconut source)
            if _coconut_match_check_5:  #392 (line in Coconut source)

                return ()  #392 (line in Coconut source)






        if _coconut_match_check_5 is False:  #387 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _failAll:', _coconut_match_args, _coconut_match_kwargs)  #387 (line in Coconut source)




@_coconut_tco  #398 (line in Coconut source)
def _withStats(e: Env, batch: BlockedFetches, perform: PerformFetch) -> PerformFetch:  #398 (line in Coconut source)
    source = dataSourceName(batch.source)  #399 (line in Coconut source)
    size = len(batch.fetches)  #400 (line in Coconut source)
    _coconut_case_match_to_5 = perform  #401 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #402 (line in Coconut source)
    if TYPE_CHECKING:  #402 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #402 (line in Coconut source)
        _coconut_match_set_name_run = _coconut_sentinel  #402 (line in Coconut source)
        run = _coconut_sentinel  #402 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, SyncFetch):  #402 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_5, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #402 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_match_temp_35[0]  #402 (line in Coconut source)
            _coconut_case_match_check_5 = True  #402 (line in Coconut source)
    if _coconut_case_match_check_5:  #402 (line in Coconut source)
        run = _coconut_match_set_name_run  #402 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #402 (line in Coconut source)
        return _coconut_tail_call_of(SyncFetch)(lambda fetches: IO(lambda: _timed(  #403 (line in Coconut source)
            e,  #404 (line in Coconut source)
            source,  #405 (line in Coconut source)
            size,  #406 (line in Coconut source)
            batch,  #407 (line in Coconut source)
            fetches,  #408 (line in Coconut source)
            lambda watched, _: run(watched),  #409 (line in Coconut source)
            IO(lambda: ()))))  #410 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #412 (line in Coconut source)
        if TYPE_CHECKING:  #412 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #412 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #412 (line in Coconut source)
            run = _coconut_sentinel  #412 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, AsyncFetch):  #412 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_5, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #412 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_36[0]  #412 (line in Coconut source)
                _coconut_case_match_check_5 = True  #412 (line in Coconut source)
        if _coconut_case_match_check_5:  #412 (line in Coconut source)
            run = _coconut_match_set_name_run  #412 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #412 (line in Coconut source)
            return _coconut_tail_call_of(AsyncFetch)(lambda fetches, inner: IO(lambda: _timed(  #413 (line in Coconut source)
                e, source, size, batch, fetches, run, inner)))  #414 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #416 (line in Coconut source)
        if TYPE_CHECKING:  #416 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #416 (line in Coconut source)
            _coconut_match_set_name_run = _coconut_sentinel  #416 (line in Coconut source)
            run = _coconut_sentinel  #416 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BackgroundFetch):  #416 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_5, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #416 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_37[0]  #416 (line in Coconut source)
                _coconut_case_match_check_5 = True  #416 (line in Coconut source)
        if _coconut_case_match_check_5:  #416 (line in Coconut source)
            run = _coconut_match_set_name_run  #416 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #416 (line in Coconut source)
            return _coconut_tail_call_of(BackgroundFetch)(lambda fetches: IO(  #417 (line in Coconut source)
                lambda: unIO(run(_timingEach(e, source, batch, fetches)))))  #418 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #401 (line in Coconut source)
        if TYPE_CHECKING:  #401 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #401 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch):  #401 (line in Coconut source)
                _coconut.match_already_handled()  #401 (line in Coconut source)
            else:  #401 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #401 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #401 (line in Coconut source)
            try: assert not _coconut.isinstance(perform, (_coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch))  #401 (line in Coconut source)
            finally: pass  #401 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withStats)  #398 (line in Coconut source)


def _timed(  #422 (line in Coconut source)
    e: Env,  #423 (line in Coconut source)
    source: str,  #424 (line in Coconut source)
    size: int,  #425 (line in Coconut source)
    batch: BlockedFetches,  #426 (line in Coconut source)
    fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]],  #427 (line in Coconut source)
    run: T.Any,  #428 (line in Coconut source)
    inner: IO[Unit]  #429 (line in Coconut source)
    ) -> Unit:  #430 (line in Coconut source)
    """Fetches some things, noting how long it took, without the time for what else happened meanwhile."""  #431 (line in Coconut source)
    batchId = nextId(e.statsBatchIdRef)  #432 (line in Coconut source)
    failures = newRef((0, 0))  #433 (line in Coconut source)
    otherTime = newRef(0)  #434 (line in Coconut source)
    watched = [  #435 (line in Coconut source)
        BlockedFetch(f.req, ResultVar(  #436 (line in Coconut source)
            _coconut_partial(_counting, e, source, batchId, callId, failures, f)))  #437 (line in Coconut source)
        for f, callId in zip(fetches, batch.callIds)]  #439 (line in Coconut source)
    start = _now()  #441 (line in Coconut source)
    unIO(run(watched, IO(lambda: _timing(inner, otherTime))))  #442 (line in Coconut source)
    _addStats(e, FetchBatch(  #443 (line in Coconut source)
        source, size, start, _now() - start - readRef(otherTime), *readRef(failures),  #444 (line in Coconut source)
        batchId, batch.callIds))  #445 (line in Coconut source)
    return ()  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed)  #422 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def _timing(io: IO[Unit], ref: T.Any) -> Unit:  #450 (line in Coconut source)
    start = _now()  #451 (line in Coconut source)
    unIO(io)  #452 (line in Coconut source)
    return _coconut_tail_call_of(modifyRef)(ref, const(_now() - start))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timing)  #450 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _counting(  #456 (line in Coconut source)
    e: Env,  #457 (line in Coconut source)
    source: str,  #458 (line in Coconut source)
    batchId: int,  #459 (line in Coconut source)
    callId: CallId,  #460 (line in Coconut source)
    failures: T.Any,  #461 (line in Coconut source)
    fetch: BlockedFetch[T.Any],  #462 (line in Coconut source)
    result: Either[BaseException, T.Any],  #463 (line in Coconut source)
    stats: Maybe[T.Any]  #464 (line in Coconut source)
    ) -> IO[Unit]:  #465 (line in Coconut source)
    standard, ignored = _failureCount(e, fetch.req, result)  #466 (line in Coconut source)
    if TYPE_CHECKING:  #467 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((s + standard, i + ignored)) for [s, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #467 (line in Coconut source)
    else:  #467 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #467 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)
            _coconut_match_check_6 = False  #467 (line in Coconut source)
            if TYPE_CHECKING:  #467 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #467 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #467 (line in Coconut source)
                s = _coconut_sentinel  #467 (line in Coconut source)
                i = _coconut_sentinel  #467 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
            if _coconut_match_args_len == 1:  #467 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #467 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2):  #467 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_38[0]  #467 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_38[1]  #467 (line in Coconut source)
                    if not _coconut_match_kwargs:  #467 (line in Coconut source)
                        _coconut_match_check_6 = True  #467 (line in Coconut source)
            if _coconut_match_check_6:  #467 (line in Coconut source)
                s = _coconut_match_set_name_s  #467 (line in Coconut source)
                i = _coconut_match_set_name_i  #467 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #467 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'atomicModifyRef(failures, def ((s, i)) => (s + standard, i + ignored))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #467 (line in Coconut source)
            if _coconut_match_check_6 is False:  #467 (line in Coconut source)
                raise _coconut_FunctionMatchError('atomicModifyRef(failures, def ((s, i)) => (s + standard, i + ignored))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
            return (s + standard, i + ignored)  #467 (line in Coconut source)

    atomicModifyRef(failures, ((lambda _coconut_lambda_arg_0: ([((s + standard, i + ignored)) for [s, i] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #467 (line in Coconut source)
    _addSourceStats(e, source, batchId, callId, stats)  #468 (line in Coconut source)
    return _coconut_tail_call_of(fetch.result.put)(result, stats)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counting)  #456 (line in Coconut source)


def _timingEach(  #472 (line in Coconut source)
    e: Env,  #473 (line in Coconut source)
    source: str,  #474 (line in Coconut source)
    batch: BlockedFetches,  #475 (line in Coconut source)
    fetches: _coconut.typing.Sequence[BlockedFetch[T.Any]]) -> _coconut.typing.Sequence[BlockedFetch[T.Any]]:  #476 (line in Coconut source)
    """The requests of a batch that's fetched in the background, each with statistics of its own."""  #478 (line in Coconut source)
    batchId = nextId(e.statsBatchIdRef)  #479 (line in Coconut source)
    start = _now()  #480 (line in Coconut source)
    return [  #481 (line in Coconut source)
        BlockedFetch(f.req, ResultVar(_coconut_partial(_timedOne, e, source, batchId, callId, start, f)))  #482 (line in Coconut source)
        for f, callId in zip(fetches, batch.callIds)]  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timingEach)  #472 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _timedOne(  #487 (line in Coconut source)
    e: Env,  #488 (line in Coconut source)
    source: str,  #489 (line in Coconut source)
    batchId: int,  #490 (line in Coconut source)
    callId: CallId,  #491 (line in Coconut source)
    start: Timestamp,  #492 (line in Coconut source)
    fetch: BlockedFetch[T.Any],  #493 (line in Coconut source)
    result: Either[BaseException, T.Any],  #494 (line in Coconut source)
    stats: Maybe[T.Any]  #495 (line in Coconut source)
    ) -> IO[Unit]:  #496 (line in Coconut source)
    _addStats(e, FetchBatch(  #497 (line in Coconut source)
        source, 1, start, _now() - start, *_failureCount(e, fetch.req, result), batchId,  #498 (line in Coconut source)
        [callId,]))  #499 (line in Coconut source)
    _addSourceStats(e, source, batchId, callId, stats)  #501 (line in Coconut source)
    return _coconut_tail_call_of(fetch.result.put)(result, stats)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timedOne)  #487 (line in Coconut source)


if TYPE_CHECKING:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    def _addSourceStats(e: Env, source: str, batchId: int, callId: CallId, stats: Maybe[T.Any]) -> Unit:  #505 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #505 (line in Coconut source)
            if _coconut.isinstance(stats, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(stats, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #505 (line in Coconut source)
                pass  #505 (line in Coconut source)
            else:  #505 (line in Coconut source)
                _coconut.match_must_be_total(stats)  #505 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #510 (line in Coconut source)
        if _coconut.isinstance(stats, Just):  #507 (line in Coconut source)
            _coconut_case_stats_0 = _coconut.fields_of(Just)(stats)[0]  #507 (line in Coconut source)
            return _addStats(  #507 (line in Coconut source)
                e, FetchDataSourceStats(callId, source, _coconut_case_stats_0, batchId))  #508 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #510 (line in Coconut source)
        if _coconut.is_instance(stats, _coconut_case_instance_2):  #510 (line in Coconut source)
            return ()  #510 (line in Coconut source)


# Doing it, starting with what goes on in the background, so that things happen at the same time:


        raise _coconut.NotImplementedError  #505 (line in Coconut source)
else:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    @_coconut_match_params('5 e, source, batchId, callId, stats', {"e": 'Env', "source": 'str', "batchId": 'int', "callId": 'CallId', "stats": 'Maybe[T.Any]', "return": 'Unit'})  #506 (line in Coconut source)
    def _addSourceStats(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #505 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #505 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #505 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #505 (line in Coconut source)
        if not _coconut_match_check_7:  #507 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("e" not in _coconut_match_kwargs) and ("source" not in _coconut_match_kwargs) and ("batchId" not in _coconut_match_kwargs) and ("callId" not in _coconut_match_kwargs):  #507 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_args[0]  #507 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_args[1]  #507 (line in Coconut source)
                _coconut_match_set_name_batchId = _coconut_match_args[2]  #507 (line in Coconut source)
                _coconut_match_set_name_callId = _coconut_match_args[3]  #507 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[4]  #507 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Just):  #507 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #507 (line in Coconut source)
                        _coconut_match_set_name_stats = _coconut_match_temp_40[0]  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_7 = True  #507 (line in Coconut source)
            if _coconut_match_check_7:  #507 (line in Coconut source)
                e = _coconut_match_set_name_e  #507 (line in Coconut source)
                source = _coconut_match_set_name_source  #507 (line in Coconut source)
                batchId = _coconut_match_set_name_batchId  #507 (line in Coconut source)
                callId = _coconut_match_set_name_callId  #507 (line in Coconut source)
                stats = _coconut_match_set_name_stats  #507 (line in Coconut source)

                return _coconut_tail_call_of(_addStats)(  #507 (line in Coconut source)
                    e, FetchDataSourceStats(callId, source, stats, batchId))  #508 (line in Coconut source)

        if not _coconut_match_check_7:  #510 (line in Coconut source)
            if _coconut_match_args_len == 5:  #510 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[4]  #510 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Nothing):  #510 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #510 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #510 (line in Coconut source)
                        if not _coconut_match_kwargs:  #510 (line in Coconut source)
                            _coconut_match_check_7 = True  #510 (line in Coconut source)
            if _coconut_match_check_7:  #510 (line in Coconut source)

                return ()  #510 (line in Coconut source)






        if _coconut_match_check_7 is False:  #505 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _addSourceStats:', _coconut_match_args, _coconut_match_kwargs)  #505 (line in Coconut source)




def _scheduleFetches(e: Env, fetches: _coconut.typing.Sequence[_FetchToDo]) -> Unit:  #516 (line in Coconut source)
    if _reports(e, ReportOutgoneFetches()):  #517 (line in Coconut source)
        for_each(  #518 (line in Coconut source)
            lambda f: atomicModifyRef(  #519 (line in Coconut source)
                e.submittedReqsRef, _coconut_partial(addToCountMap, f.batch.source, len(f.batch.fetches))),  #520 (line in Coconut source)
            fetches)  #522 (line in Coconut source)
    if e.flags.trace >= 1:  #524 (line in Coconut source)
        print("Batch data fetch round: " + ", ".join(  #525 (line in Coconut source)
            (f"{len(f.batch.fetches)} {dataSourceName(f.batch.source)} {_kind(f.perform)}"  #526 (line in Coconut source)
            for f in fetches)))  #527 (line in Coconut source)
    for_each(  #529 (line in Coconut source)
        lambda f: unIO(f.perform.run(f.batch.fetches)),  #530 (line in Coconut source)
        [f for f in fetches if (isinstance)(f.perform, BackgroundFetch)])  #531 (line in Coconut source)
    unIO(reduce(  #533 (line in Coconut source)
        lambda inner, f: T.cast(T.Any, f.perform).run(f.batch.fetches, inner),  #534 (line in Coconut source)
        [f for f in reversed(fetches) if (isinstance)(f.perform, AsyncFetch)],  #535 (line in Coconut source)
        IO(lambda: for_each(  #536 (line in Coconut source)
            lambda f: unIO(f.perform.run(f.batch.fetches)),  #537 (line in Coconut source)
            [f for f in fetches if (isinstance)(f.perform, SyncFetch)]) or ())))  #538 (line in Coconut source)
    return ()  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scheduleFetches)  #516 (line in Coconut source)


if TYPE_CHECKING:  #544 (line in Coconut source)
    def _kind(perform: PerformFetch) -> str:  #544 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #544 (line in Coconut source)
            if _coconut.isinstance(perform, _coconut.unhandled_data_type(SyncFetch, 1)[0] or SyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(AsyncFetch, 1)[0] or AsyncFetch) or _coconut.isinstance(perform, _coconut.unhandled_data_type(BackgroundFetch, 1)[0] or BackgroundFetch):  #544 (line in Coconut source)
                pass  #544 (line in Coconut source)
            else:  #544 (line in Coconut source)
                _coconut.match_must_be_total(perform)  #544 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #547 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #548 (line in Coconut source)
        if _coconut.isinstance(perform, SyncFetch):  #546 (line in Coconut source)
            return "sync"  #546 (line in Coconut source)
        if _coconut.isinstance(perform, AsyncFetch):  #547 (line in Coconut source)
            return "async"  #547 (line in Coconut source)
        if _coconut.isinstance(perform, BackgroundFetch):  #548 (line in Coconut source)
            return "background"  #548 (line in Coconut source)


        raise _coconut.NotImplementedError  #544 (line in Coconut source)
else:  #544 (line in Coconut source)
    @_coconut_match_params('1 perform', {"perform": 'PerformFetch', "return": 'str'})  #544 (line in Coconut source)
    def _kind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #544 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #544 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #544 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #544 (line in Coconut source)
        if not _coconut_match_check_8:  #546 (line in Coconut source)
            if _coconut_match_args_len == 1:  #546 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, SyncFetch):  #546 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, SyncFetch, 'SyncFetch', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #546 (line in Coconut source)
                        if not _coconut_match_kwargs:  #546 (line in Coconut source)
                            _coconut_match_check_8 = True  #546 (line in Coconut source)
            if _coconut_match_check_8:  #546 (line in Coconut source)

                return "sync"  #546 (line in Coconut source)

        if not _coconut_match_check_8:  #547 (line in Coconut source)
            if _coconut_match_args_len == 1:  #547 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #547 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, AsyncFetch):  #547 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, AsyncFetch, 'AsyncFetch', 1)  # type: _coconut_matched_fields  #547 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #547 (line in Coconut source)
                        if not _coconut_match_kwargs:  #547 (line in Coconut source)
                            _coconut_match_check_8 = True  #547 (line in Coconut source)
            if _coconut_match_check_8:  #547 (line in Coconut source)

                return "async"  #547 (line in Coconut source)

        if not _coconut_match_check_8:  #548 (line in Coconut source)
            if _coconut_match_args_len == 1:  #548 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, BackgroundFetch):  #548 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, BackgroundFetch, 'BackgroundFetch', 1)  # type: _coconut_matched_fields  #548 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #548 (line in Coconut source)
                        if not _coconut_match_kwargs:  #548 (line in Coconut source)
                            _coconut_match_check_8 = True  #548 (line in Coconut source)
            if _coconut_match_check_8:  #548 (line in Coconut source)

                return "background"  #548 (line in Coconut source)



        if _coconut_match_check_8 is False:  #544 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kind:', _coconut_match_args, _coconut_match_kwargs)  #544 (line in Coconut source)




__all__ = [  #551 (line in Coconut source)
    "dataFetch",  #552 (line in Coconut source)
    "dataFetchWithShow",  #553 (line in Coconut source)
    "uncachedRequest",  #554 (line in Coconut source)
    "cacheResult",  #555 (line in Coconut source)
    "cacheResultWithShow",  #556 (line in Coconut source)
    "cacheRequest",  #557 (line in Coconut source)
    "dupableCacheRequest",  #558 (line in Coconut source)
    "performRequestStore",  #559 (line in Coconut source)
    "performFetches"]  #560 (line in Coconut source)
