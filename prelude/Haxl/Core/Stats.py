#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f789396

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Haxl/Core/Stats.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Stats: statistics of what was fetched, and how long it took.

(Haskell's also count the bytes that were allocated, which Python doesn't.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import time as _time  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #13 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #14 (line in Coconut source)

#: how long something took
if TYPE_CHECKING:  #17 (line in Coconut source)
    Microseconds = _coconut.TypeAliasType("Microseconds", 'int')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Microseconds = _coconut_type_alias('Microseconds', 'int', _coconut.globals())  #17 (line in Coconut source)


#: microseconds since 1970
if TYPE_CHECKING:  #20 (line in Coconut source)
    Timestamp = _coconut.TypeAliasType("Timestamp", 'int')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Timestamp = _coconut_type_alias('Timestamp', 'int', _coconut.globals())  #20 (line in Coconut source)


#: what tells one fetch, or memoized computation, from others
if TYPE_CHECKING:  #23 (line in Coconut source)
    CallId = _coconut.TypeAliasType("CallId", 'int')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    CallId = _coconut_type_alias('CallId', 'int', _coconut.globals())  #23 (line in Coconut source)



def _now() -> Timestamp:  #26 (line in Coconut source)
    return _time.time_ns() // 1000  #26 (line in Coconut source)


#: getTimestamp :: IO Timestamp
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_now)  #26 (line in Coconut source)


getTimestamp: IO[Timestamp] = IO(_now)  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


class DataSourceStats(_coconut.typing.NamedTuple("DataSourceStats", [("stats", 'T.Any')])):  #33 (line in Coconut source)
    """
    data DataSourceStats = forall a. (Typeable a, Show a, Eq a, ToJSON a) => DataSourceStats a
    -- whatever a data source has to say about a fetch (putResultWithStats)
    """  #37 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('stats',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        stats: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stats,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

    def __show__(self) -> str:  #39 (line in Coconut source)
        return "DataSourceStats " + show(self.stats)  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stats',))  #39 (line in Coconut source)

class _coconut_union_FetchStats(_coconut.union_base):  #42 (line in Coconut source)
    """
    data FetchStats
    -- a batch of fetches (FetchStats, which is called FetchBatch here), one
    --  request and what asked for it (FetchCall, if ReportFetchStack is set), a
    --  memoized computation (MemoCall), a time of waiting for fetches
    --  (FetchWait), or what a data source said (FetchDataSourceStats)
    """  #49 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FetchBatch], _coconut.typing.Type[FetchCall], _coconut.typing.Type[MemoCall], _coconut.typing.Type[FetchWait], _coconut.typing.Type[FetchDataSourceStats]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FetchStats]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('FetchBatch', 'FetchCall', 'MemoCall', 'FetchWait', 'FetchDataSourceStats')  #42 (line in Coconut source)

    if TYPE_CHECKING:  #75 (line in Coconut source)
        def __toJSON__(self: FetchStats) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #75 (line in Coconut source)
                if _coconut.isinstance(self, FetchBatch) or _coconut.isinstance(self, FetchCall) or _coconut.isinstance(self, MemoCall) or _coconut.isinstance(self, FetchWait) or _coconut.isinstance(self, FetchDataSourceStats):  #75 (line in Coconut source)
                    pass  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #75 (line in Coconut source)
            if _coconut.isinstance(self, FetchBatch):  #78 (line in Coconut source)
                _coconut_case_source_0 = self.fetchDataSource  #80 (line in Coconut source)
                size = self.fetchBatchSize  #80 (line in Coconut source)
                start = self.fetchStart  #80 (line in Coconut source)
                _coconut_case_duration_0 = self.fetchDuration  #80 (line in Coconut source)
                failures = self.fetchFailures  #80 (line in Coconut source)
                ignored = self.fetchIgnoredFailures  #80 (line in Coconut source)
                _coconut_case_bid_0 = self.fetchBatchId  #80 (line in Coconut source)
                ids = self.fetchIds  #80 (line in Coconut source)
                return {"type": "FetchStats",  #80 (line in Coconut source)
                    "datasource": _coconut_case_source_0,  #81 (line in Coconut source)
                    "fetches": size,  #82 (line in Coconut source)
                    "start": start,  #83 (line in Coconut source)
                    "duration": _coconut_case_duration_0,  #84 (line in Coconut source)
                    "failures": failures,  #85 (line in Coconut source)
                    "ignoredFailures": ignored,  #86 (line in Coconut source)
                    "batchid": _coconut_case_bid_0,  #87 (line in Coconut source)
                    "fetchids": list(ids)}  #88 (line in Coconut source)
            if _coconut.isinstance(self, FetchCall):  #90 (line in Coconut source)
                req = self.fetchReq  #91 (line in Coconut source)
                stack = self.fetchStack  #91 (line in Coconut source)
                fid = self.fetchStatId  #91 (line in Coconut source)
                return {"type": "FetchCall",  #91 (line in Coconut source)
                    "request": req,  #92 (line in Coconut source)
                    "stack": list(stack),  #93 (line in Coconut source)
                    "fetchid": fid}  #94 (line in Coconut source)
            if _coconut.isinstance(self, MemoCall):  #96 (line in Coconut source)
                cid = self.memoStatId  #96 (line in Coconut source)
                return {"type": "MemoCall", "callid": cid}  #96 (line in Coconut source)
            if _coconut.isinstance(self, FetchWait):  #97 (line in Coconut source)
                _coconut_case_duration_1 = self.fetchWaitDuration  #97 (line in Coconut source)
                return {"type": "FetchWait", "duration": _coconut_case_duration_1}  #97 (line in Coconut source)
            if _coconut.isinstance(self, FetchDataSourceStats):  #98 (line in Coconut source)
                _coconut_case_source_1 = self.fetchDsStatsDataSource  #99 (line in Coconut source)
                stats = self.fetchDsStatsStats  #99 (line in Coconut source)
                _coconut_case_bid_1 = self.fetchDsBatchId  #99 (line in Coconut source)
                return {"type": "FetchDataSourceStats",  #99 (line in Coconut source)
                    "datasource": _coconut_case_source_1,  #100 (line in Coconut source)
                    "stats": toJSON(stats.stats),  #101 (line in Coconut source)
                    "batchid": _coconut_case_bid_1}  #102 (line in Coconut source)


            raise _coconut.NotImplementedError  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Any'}, classdict=_coconut.locals())  #75 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #75 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            if not _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, FetchBatch):  #77 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FetchBatch and _coconut.len(_coconut_match_temp_0) == 8 else _coconut_match_data_fields(_coconut_match_temp_0, FetchBatch, 'FetchBatch', 8)  #77 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_source = _coconut_match_temp_1[0]  #77 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_1[1]  #77 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_1[2]  #77 (line in Coconut source)
                            _coconut_match_set_name_duration = _coconut_match_temp_1[3]  #77 (line in Coconut source)
                            _coconut_match_set_name_failures = _coconut_match_temp_1[4]  #77 (line in Coconut source)
                            _coconut_match_set_name_ignored = _coconut_match_temp_1[5]  #77 (line in Coconut source)
                            _coconut_match_set_name_bid = _coconut_match_temp_1[6]  #77 (line in Coconut source)
                            _coconut_match_set_name_ids = _coconut_match_temp_1[7]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    source = _coconut_match_set_name_source  #77 (line in Coconut source)
                    size = _coconut_match_set_name_size  #77 (line in Coconut source)
                    start = _coconut_match_set_name_start  #77 (line in Coconut source)
                    duration = _coconut_match_set_name_duration  #77 (line in Coconut source)
                    failures = _coconut_match_set_name_failures  #77 (line in Coconut source)
                    ignored = _coconut_match_set_name_ignored  #77 (line in Coconut source)
                    bid = _coconut_match_set_name_bid  #77 (line in Coconut source)
                    ids = _coconut_match_set_name_ids  #77 (line in Coconut source)

                    return {"type": "FetchStats",  #80 (line in Coconut source)
                        "datasource": source,  #81 (line in Coconut source)
                        "fetches": size,  #82 (line in Coconut source)
                        "start": start,  #83 (line in Coconut source)
                        "duration": duration,  #84 (line in Coconut source)
                        "failures": failures,  #85 (line in Coconut source)
                        "ignoredFailures": ignored,  #86 (line in Coconut source)
                        "batchid": bid,  #87 (line in Coconut source)
                        "fetchids": list(ids)}  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, FetchCall):  #90 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FetchCall and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, FetchCall, 'FetchCall', 3)  #90 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_req = _coconut_match_temp_3[0]  #90 (line in Coconut source)
                            _coconut_match_set_name_stack = _coconut_match_temp_3[1]  #90 (line in Coconut source)
                            _coconut_match_set_name_fid = _coconut_match_temp_3[2]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    req = _coconut_match_set_name_req  #90 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #90 (line in Coconut source)
                    fid = _coconut_match_set_name_fid  #90 (line in Coconut source)

                    return {"type": "FetchCall",  #91 (line in Coconut source)
                        "request": req,  #92 (line in Coconut source)
                        "stack": list(stack),  #93 (line in Coconut source)
                        "fetchid": fid}  #94 (line in Coconut source)

            if not _coconut_match_check_0:  #96 (line in Coconut source)
                if _coconut_match_args_len == 1:  #96 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, MemoCall):  #96 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MemoCall and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, MemoCall, 'MemoCall', 1)  #96 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #96 (line in Coconut source)
                            _coconut_match_set_name_cid = _coconut_match_temp_5[0]  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    cid = _coconut_match_set_name_cid  #96 (line in Coconut source)

                    return {"type": "MemoCall", "callid": cid}  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, FetchWait):  #97 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is FetchWait and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, FetchWait, 'FetchWait', 3)  #97 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #97 (line in Coconut source)
                            _coconut_match_set_name_duration = _coconut_match_temp_7[2]  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    duration = _coconut_match_set_name_duration  #97 (line in Coconut source)

                    return {"type": "FetchWait", "duration": duration}  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, FetchDataSourceStats):  #98 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FetchDataSourceStats and _coconut.len(_coconut_match_temp_8) == 4 else _coconut_match_data_fields(_coconut_match_temp_8, FetchDataSourceStats, 'FetchDataSourceStats', 4)  #98 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #98 (line in Coconut source)
                            _coconut_match_set_name_source = _coconut_match_temp_9[1]  #98 (line in Coconut source)
                            _coconut_match_set_name_stats = _coconut_match_temp_9[2]  #98 (line in Coconut source)
                            _coconut_match_set_name_bid = _coconut_match_temp_9[3]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    source = _coconut_match_set_name_source  #98 (line in Coconut source)
                    stats = _coconut_match_set_name_stats  #98 (line in Coconut source)
                    bid = _coconut_match_set_name_bid  #98 (line in Coconut source)

                    return {"type": "FetchDataSourceStats",  #99 (line in Coconut source)
                        "datasource": source,  #100 (line in Coconut source)
                        "stats": toJSON(stats.stats),  #101 (line in Coconut source)
                        "batchid": bid}  #102 (line in Coconut source)



            if _coconut_match_check_0 is False:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FetchStats'))(_coconut_union_FetchStats)  #42 (line in Coconut source)
class FetchBatch(_coconut_union_FetchStats, _coconut.typing.NamedTuple("FetchBatch", [("fetchDataSource", 'str'), ("fetchBatchSize", 'int'), ("fetchStart", 'Timestamp'), ("fetchDuration", 'Microseconds'), ("fetchFailures", 'int'), ("fetchIgnoredFailures", 'int'), ("fetchBatchId", 'int'), ("fetchIds", '_coconut.typing.Sequence[CallId]')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('fetchDataSource', 'fetchBatchSize', 'fetchStart', 'fetchDuration', 'fetchFailures', 'fetchIgnoredFailures', 'fetchBatchId', 'fetchIds')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        fetchDataSource: str  #50 (line in Coconut source)
        fetchBatchSize: int  #50 (line in Coconut source)
        fetchStart: Timestamp  #50 (line in Coconut source)
        fetchDuration: Microseconds  #50 (line in Coconut source)
        fetchFailures: int  #50 (line in Coconut source)
        fetchIgnoredFailures: int  #50 (line in Coconut source)
        fetchBatchId: int  #50 (line in Coconut source)
        fetchIds: _coconut.typing.Sequence[CallId]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchDataSource, fetchBatchSize, fetchStart, fetchDuration, fetchFailures, fetchIgnoredFailures, fetchBatchId, fetchIds,) = _coconut.data_field_getters(8)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchDataSource', 'fetchBatchSize', 'fetchStart', 'fetchDuration', 'fetchFailures', 'fetchIgnoredFailures', 'fetchBatchId', 'fetchIds'))  #50 (line in Coconut source)
class FetchCall(_coconut_union_FetchStats, _coconut.typing.NamedTuple("FetchCall", [("fetchReq", 'str'), ("fetchStack", '_coconut.typing.Sequence[str]'), ("fetchStatId", 'CallId')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('fetchReq', 'fetchStack', 'fetchStatId')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        fetchReq: str  #60 (line in Coconut source)
        fetchStack: _coconut.typing.Sequence[str]  #60 (line in Coconut source)
        fetchStatId: CallId  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchReq, fetchStack, fetchStatId,) = _coconut.data_field_getters(3)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchReq', 'fetchStack', 'fetchStatId'))  #60 (line in Coconut source)
class MemoCall(_coconut_union_FetchStats, _coconut.typing.NamedTuple("MemoCall", [("memoStatId", 'CallId')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('memoStatId',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        memoStatId: CallId  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (memoStatId,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('memoStatId',))  #61 (line in Coconut source)
class FetchWait(_coconut_union_FetchStats, _coconut.typing.NamedTuple("FetchWait", [("fetchWaitReqs", 'T.Mapping[str, int]'), ("fetchWaitStart", 'Timestamp'), ("fetchWaitDuration", 'Microseconds')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('fetchWaitReqs', 'fetchWaitStart', 'fetchWaitDuration')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        fetchWaitReqs: T.Mapping[str, int]  #62 (line in Coconut source)
        fetchWaitStart: Timestamp  #62 (line in Coconut source)
        fetchWaitDuration: Microseconds  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchWaitReqs, fetchWaitStart, fetchWaitDuration,) = _coconut.data_field_getters(3)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchWaitReqs', 'fetchWaitStart', 'fetchWaitDuration'))  #62 (line in Coconut source)
class FetchDataSourceStats(_coconut_union_FetchStats, _coconut.typing.NamedTuple("FetchDataSourceStats", [("fetchDsStatsCallId", 'CallId'), ("fetchDsStatsDataSource", 'str'), ("fetchDsStatsStats", 'DataSourceStats'), ("fetchDsBatchId", 'int')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('fetchDsStatsCallId', 'fetchDsStatsDataSource', 'fetchDsStatsStats', 'fetchDsBatchId')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        fetchDsStatsCallId: CallId  #67 (line in Coconut source)
        fetchDsStatsDataSource: str  #67 (line in Coconut source)
        fetchDsStatsStats: DataSourceStats  #67 (line in Coconut source)
        fetchDsBatchId: int  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchDsStatsCallId, fetchDsStatsDataSource, fetchDsStatsStats, fetchDsBatchId,) = _coconut.data_field_getters(4)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchDsStatsCallId', 'fetchDsStatsDataSource', 'fetchDsStatsStats', 'fetchDsBatchId'))  #67 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    FetchStats = FetchBatch | FetchCall | MemoCall | FetchWait | FetchDataSourceStats  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_FetchStats.__union_variants__ = (FetchBatch, FetchCall, MemoCall, FetchWait, FetchDataSourceStats)  #42 (line in Coconut source)
    _coconut_union_FetchStats.__union__ = _coconut_union_FetchStats  #42 (line in Coconut source)
    FetchStats = _coconut_union_FetchStats  #42 (line in Coconut source)

class Stats(_coconut.typing.NamedTuple("Stats", [("fetches", '_coconut.typing.Sequence[FetchStats]')])):  #106 (line in Coconut source)
    """
    newtype Stats = Stats [FetchStats]
    -- what has happened, latest first
    """  #110 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('fetches',)  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        fetches: _coconut.typing.Sequence[FetchStats]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetches,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

    @staticmethod  #111 (line in Coconut source)
    def __mempty__() -> Stats:  #112 (line in Coconut source)
        return emptyStats  #112 (line in Coconut source)


    def __mappend__(self, other: Stats) -> Stats:  #114 (line in Coconut source)
        return Stats([*self.fetches, *other.fetches])  #114 (line in Coconut source)


#: when nothing has happened yet

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetches',))  #114 (line in Coconut source)

emptyStats: Stats = Stats([])  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


def numFetches(stats: Stats) -> int:  #121 (line in Coconut source)
    """
    numFetches :: Stats -> Int
    -- how many things were fetched
    """  #125 (line in Coconut source)
    return sum((b.fetchBatchSize for b in _batches(stats)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numFetches)  #121 (line in Coconut source)


def _batches(stats: Stats) -> _coconut.typing.Sequence[FetchBatch]:  #129 (line in Coconut source)
    return [s for s in stats.fetches if (isinstance)(s, FetchBatch)]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batches)  #129 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #134 (line in Coconut source)

def aggregateFetchBatches(func: _coconut.typing.Callable[[_coconut.typing.Sequence[FetchBatch]], _coconut_typevar_A_0], stats: Stats) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #134 (line in Coconut source)
    """
    aggregateFetchBatches :: ([FetchStats] -> a) -> Stats -> [a]
    -- what func makes of each batch, latest first. (A data source that fetches in
    --  the background can have statistics for each of a batch's requests.)
    """  #139 (line in Coconut source)
    _coconut_where_grouped_0 = (collectby)(((lambda _coconut_obj: _coconut_obj.fetchBatchId) if TYPE_CHECKING else _coconut.operator.attrgetter("fetchBatchId")), _batches(stats))  #141 (line in Coconut source)


    return [func(_coconut_where_grouped_0[bid]) for bid in sorted(_coconut_where_grouped_0, reverse=True)]  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(aggregateFetchBatches)  #134 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def _started(s: FetchStats) -> Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])]:  #144 (line in Coconut source)
        """When something started, and when it ended."""  #144 (line in Coconut source)

        if _coconut.isinstance(s, FetchBatch):  #147 (line in Coconut source)
            _coconut_case_s_0 = s  #147 (line in Coconut source)
            return Just(  #147 (line in Coconut source)
                (_coconut_case_s_0.fetchStart, _coconut_case_s_0.fetchStart + _coconut_case_s_0.fetchDuration))  #148 (line in Coconut source)
        if _coconut.isinstance(s, FetchWait):  #150 (line in Coconut source)
            start = s.fetchWaitStart  #150 (line in Coconut source)
            duration = s.fetchWaitDuration  #150 (line in Coconut source)
            return Just((start, start + duration))  #150 (line in Coconut source)
        return nothing  #151 (line in Coconut source)


else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'FetchStats', "return": 'Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])]'})  #144 (line in Coconut source)
    def _started(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        """When something started, and when it ended."""  #144 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #144 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #147 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, FetchBatch):  #147 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_10  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                s = _coconut_match_set_name_s  #147 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #147 (line in Coconut source)
                    (s.fetchStart, s.fetchStart + s.fetchDuration))  #148 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, FetchWait):  #150 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is FetchWait and _coconut.len(_coconut_match_temp_11) == 3 else _coconut_match_data_fields(_coconut_match_temp_11, FetchWait, 'FetchWait', 3)  #150 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_12[1]  #150 (line in Coconut source)
                        _coconut_match_set_name_duration = _coconut_match_temp_12[2]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                start = _coconut_match_set_name_start  #150 (line in Coconut source)
                duration = _coconut_match_set_name_duration  #150 (line in Coconut source)

                return _coconut_tail_call_of(Just)((start, start + duration))  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)

                return nothing  #151 (line in Coconut source)



        if _coconut_match_check_1 is False:  #144 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _started', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)




_DASHES = 50  #154 (line in Coconut source)


def ppStats(stats: Stats) -> str:  #157 (line in Coconut source)
    """
    ppStats :: Stats -> String
    -- a line for each batch of fetches (* while it was going) and for each time
    --  that there was nothing to do but wait (.), first to last
    """  #162 (line in Coconut source)
    shown = [  #163 (line in Coconut source)
        s for s in reversed(stats.fetches)  #164 (line in Coconut source)
        if (isinstance)(s, (FetchBatch, FetchWait, FetchDataSourceStats))]  #165 (line in Coconut source)
    times = [*catMaybes([_started(s) for s in shown]),]  #167 (line in Coconut source)
    first = min((start for start, _ in times), default=0)  #168 (line in Coconut source)
    dash = (max((end for _, end in times), default=0) - first) // _DASHES  #169 (line in Coconut source)
    return "\n".join(  #170 (line in Coconut source)
        (f"[{_timeline(s, first, dash)}] {i} - {ppFetchStats(s)}"  #171 (line in Coconut source)
        for i, s in enumerate(shown, 1)))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppStats)  #157 (line in Coconut source)


def _timeline(s: FetchStats, first: Timestamp, dash: Microseconds) -> str:  #176 (line in Coconut source)
    return "".join(  #176 (line in Coconut source)
        (_symbol(s) if _wasRunning(  #177 (line in Coconut source)
            _started(s), first + t * dash, first + (t + 1) * dash  #178 (line in Coconut source)
        ) else "-"  #179 (line in Coconut source)
        for t in range(_DASHES)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timeline)  #176 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    def _wasRunning(times: Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])], t1: Timestamp, t2: Timestamp) -> bool:  #184 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        if _coconut.isinstance(times, Just) and _coconut.bool():  #186 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Just)(times)[0]  #186 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #186 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #186 (line in Coconut source)
            start = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #186 (line in Coconut source)
            end = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #186 (line in Coconut source)
            return end >= t1 and start < t2  #186 (line in Coconut source)
        return False  #187 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_match_params('1 times, t1, t2', {"times": 'Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])]', "t1": 'Timestamp', "t2": 'Timestamp', "return": 'bool'})  #184 (line in Coconut source)
    def _wasRunning(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
        if not _coconut_match_check_2:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #186 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Just):  #186 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    _coconut_match_set_name_t1 = _coconut_match_temp_14  #186 (line in Coconut source)
                    _coconut_match_set_name_t2 = _coconut_match_temp_15  #186 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #186 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #186 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #186 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_17[0]  #186 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_17[1]  #186 (line in Coconut source)
                            if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                start = _coconut_match_set_name_start  #186 (line in Coconut source)
                end = _coconut_match_set_name_end  #186 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #186 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #186 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #186 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _wasRunning\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #186 (line in Coconut source)

                return end >= t1 and start < t2  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 3:  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)

                return False  #187 (line in Coconut source)



        if _coconut_match_check_2 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wasRunning', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




if TYPE_CHECKING:  #190 (line in Coconut source)
    def _symbol(s: FetchStats) -> str:  #190 (line in Coconut source)

        if _coconut.isinstance(s, FetchBatch):  #192 (line in Coconut source)
            return "*"  #192 (line in Coconut source)
        if _coconut.isinstance(s, FetchWait):  #193 (line in Coconut source)
            return "."  #193 (line in Coconut source)
        return "?"  #194 (line in Coconut source)


else:  #190 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'FetchStats', "return": 'str'})  #190 (line in Coconut source)
    def _symbol(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        if not _coconut_match_check_3:  #192 (line in Coconut source)
            if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], FetchBatch):  #192 (line in Coconut source)
                    if not _coconut_match_kwargs:  #192 (line in Coconut source)
                        _coconut_match_check_3 = True  #192 (line in Coconut source)
            if _coconut_match_check_3:  #192 (line in Coconut source)

                return "*"  #192 (line in Coconut source)

        if not _coconut_match_check_3:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], FetchWait):  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_3 = True  #193 (line in Coconut source)
            if _coconut_match_check_3:  #193 (line in Coconut source)

                return "."  #193 (line in Coconut source)

        if not _coconut_match_check_3:  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_3 = True  #194 (line in Coconut source)
            if _coconut_match_check_3:  #194 (line in Coconut source)

                return "?"  #194 (line in Coconut source)



        if _coconut_match_check_3 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _symbol', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




if TYPE_CHECKING:  #197 (line in Coconut source)
    def ppFetchStats(s: FetchStats) -> str:  #197 (line in Coconut source)
        """
    ppFetchStats :: FetchStats -> String
    """  #197 (line in Coconut source)

        if _coconut.isinstance(s, FetchBatch):  #202 (line in Coconut source)
            _coconut_case_s_1 = s  #202 (line in Coconut source)
            return (f"{_coconut_case_s_1.fetchDataSource}: {_coconut_case_s_1.fetchBatchSize} fetches "  #203 (line in Coconut source)
                + f"({_coconut_case_s_1.fetchDuration / 1000:.2f}ms, {_coconut_case_s_1.fetchFailures} failures)")  #204 (line in Coconut source)
        if _coconut.isinstance(s, FetchCall):  #206 (line in Coconut source)
            req = s.fetchReq  #206 (line in Coconut source)
            stack = s.fetchStack  #206 (line in Coconut source)
            return show(req) + "\n" + show(list(stack))  #206 (line in Coconut source)
        if _coconut.isinstance(s, MemoCall):  #207 (line in Coconut source)
            return ""  #207 (line in Coconut source)
        if _coconut.isinstance(s, FetchWait):  #208 (line in Coconut source)
            reqs = s.fetchWaitReqs  #208 (line in Coconut source)
            duration = s.fetchWaitDuration  #208 (line in Coconut source)
            return f"{_blockedOn(reqs)} ({duration / 1000:.2f}ms)"  #208 (line in Coconut source)
        if _coconut.isinstance(s, FetchDataSourceStats):  #209 (line in Coconut source)
            source = s.fetchDsStatsDataSource  #209 (line in Coconut source)
            stats = s.fetchDsStatsStats  #209 (line in Coconut source)
            return f"{source} (stats): {show(stats)}"  #209 (line in Coconut source)


        raise _coconut.NotImplementedError  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'FetchStats', "return": 'str'})  #197 (line in Coconut source)
    def ppFetchStats(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """
    ppFetchStats :: FetchStats -> String
    """  #197 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
        if not _coconut_match_check_4:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #202 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_18, FetchBatch):  #202 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_18  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_4 = True  #202 (line in Coconut source)
            if _coconut_match_check_4:  #202 (line in Coconut source)
                s = _coconut_match_set_name_s  #202 (line in Coconut source)

                return (f"{s.fetchDataSource}: {s.fetchBatchSize} fetches "  #203 (line in Coconut source)
                    + f"({s.fetchDuration / 1000:.2f}ms, {s.fetchFailures} failures)")  #204 (line in Coconut source)

        if not _coconut_match_check_4:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, FetchCall):  #206 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is FetchCall and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, FetchCall, 'FetchCall', 3)  #206 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_20[0]  #206 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_20[1]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_4 = True  #206 (line in Coconut source)
            if _coconut_match_check_4:  #206 (line in Coconut source)
                req = _coconut_match_set_name_req  #206 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #206 (line in Coconut source)

                return show(req) + "\n" + show(list(stack))  #206 (line in Coconut source)

        if not _coconut_match_check_4:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1:  #207 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, MemoCall):  #207 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is MemoCall and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, MemoCall, 'MemoCall', 1)  #207 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_4 = True  #207 (line in Coconut source)
            if _coconut_match_check_4:  #207 (line in Coconut source)

                return ""  #207 (line in Coconut source)

        if not _coconut_match_check_4:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, FetchWait):  #208 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is FetchWait and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, FetchWait, 'FetchWait', 3)  #208 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_reqs = _coconut_match_temp_24[0]  #208 (line in Coconut source)
                        _coconut_match_set_name_duration = _coconut_match_temp_24[2]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_4 = True  #208 (line in Coconut source)
            if _coconut_match_check_4:  #208 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #208 (line in Coconut source)
                duration = _coconut_match_set_name_duration  #208 (line in Coconut source)

                return f"{_blockedOn(reqs)} ({duration / 1000:.2f}ms)"  #208 (line in Coconut source)

        if not _coconut_match_check_4:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, FetchDataSourceStats):  #209 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is FetchDataSourceStats and _coconut.len(_coconut_match_temp_25) == 4 else _coconut_match_data_fields(_coconut_match_temp_25, FetchDataSourceStats, 'FetchDataSourceStats', 4)  #209 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_26[1]  #209 (line in Coconut source)
                        _coconut_match_set_name_stats = _coconut_match_temp_26[2]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_4 = True  #209 (line in Coconut source)
            if _coconut_match_check_4:  #209 (line in Coconut source)
                source = _coconut_match_set_name_source  #209 (line in Coconut source)
                stats = _coconut_match_set_name_stats  #209 (line in Coconut source)

                return f"{source} (stats): {show(stats)}"  #209 (line in Coconut source)



        if _coconut_match_check_4 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ppFetchStats', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




if TYPE_CHECKING:  #212 (line in Coconut source)
    def _blockedOn(reqs: T.Mapping[str, int]) -> str:  #212 (line in Coconut source)

        if not reqs:  #214 (line in Coconut source)
            return "unexpected: Blocked on nothing"  #214 (line in Coconut source)
        if len(reqs) <= 2:  #215 (line in Coconut source)
            return "Blocked on " + ",".join(  #215 (line in Coconut source)
                (f"{source} ({n} reqs)" for source, n in reqs.items()))  #216 (line in Coconut source)
        return f"Blocked on {len(reqs)} sources ({sum(reqs.values())} reqs)"  #218 (line in Coconut source)


# Profiles:

#: what withLabel names a computation
else:  #212 (line in Coconut source)
    @_coconut_match_params('0 reqs', {"reqs": 'T.Mapping[str, int]', "return": 'str'})  #212 (line in Coconut source)
    def _blockedOn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_5:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("reqs" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reqs")  #214 (line in Coconut source)
                _coconut_match_set_name_reqs = _coconut_match_temp_27  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_5 = True  #214 (line in Coconut source)
            if _coconut_match_check_5:  #214 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #214 (line in Coconut source)
                if not reqs:  #214 (line in Coconut source)

                    return "unexpected: Blocked on nothing"  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_5 = False  #214 (line in Coconut source)

        if not _coconut_match_check_5:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("reqs" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reqs")  #215 (line in Coconut source)
                _coconut_match_set_name_reqs = _coconut_match_temp_28  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_5 = True  #215 (line in Coconut source)
            if _coconut_match_check_5:  #215 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #215 (line in Coconut source)
                if len(reqs) <= 2:  #215 (line in Coconut source)

                    return "Blocked on " + ",".join(  #215 (line in Coconut source)
                        (f"{source} ({n} reqs)" for source, n in reqs.items()))  #216 (line in Coconut source)
                else:  #215 (line in Coconut source)
                    _coconut_match_check_5 = False  #215 (line in Coconut source)

        if not _coconut_match_check_5:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("reqs" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reqs")  #218 (line in Coconut source)
                _coconut_match_set_name_reqs = _coconut_match_temp_29  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_5 = True  #218 (line in Coconut source)
            if _coconut_match_check_5:  #218 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #218 (line in Coconut source)

                return f"Blocked on {len(reqs)} sources ({sum(reqs.values())} reqs)"  #218 (line in Coconut source)






        if _coconut_match_check_5 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _blockedOn', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




if TYPE_CHECKING:  #224 (line in Coconut source)
    ProfileLabel = _coconut.TypeAliasType("ProfileLabel", 'str')  # type: _coconut.typing.TypeAlias  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    ProfileLabel = _coconut_type_alias('ProfileLabel', 'str', _coconut.globals())  #224 (line in Coconut source)


#: what tells a label from the same one inside of others
if TYPE_CHECKING:  #227 (line in Coconut source)
    ProfileKey = _coconut.TypeAliasType("ProfileKey", 'int')  # type: _coconut.typing.TypeAlias  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    ProfileKey = _coconut_type_alias('ProfileKey', 'int', _coconut.globals())  #227 (line in Coconut source)



class ProfileFetch(_coconut.typing.NamedTuple("ProfileFetch", [("profileFetchFetchId", 'CallId'), ("profileFetchMemoId", 'CallId'), ("profileFetchWasCached", 'bool')])):  #230 (line in Coconut source)
    """
    data ProfileFetch
    -- a request that a computation made, and the memoized computation it was in (or -1)
    """  #238 (line in Coconut source)


    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ('profileFetchFetchId', 'profileFetchMemoId', 'profileFetchWasCached')  #230 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        profileFetchFetchId: CallId  #230 (line in Coconut source)
        profileFetchMemoId: CallId  #230 (line in Coconut source)
        profileFetchWasCached: bool  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #230 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #230 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profileFetchFetchId, profileFetchMemoId, profileFetchWasCached,) = _coconut.data_field_getters(3)  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profileFetchFetchId', 'profileFetchMemoId', 'profileFetchWasCached'))  #230 (line in Coconut source)

class ProfileMemo(_coconut.typing.NamedTuple("ProfileMemo", [("profileMemoId", 'CallId'), ("profileMemoWasCached", 'bool')])):  #241 (line in Coconut source)
    """
    data ProfileMemo
    -- a memoized computation that a computation used
    """  #245 (line in Coconut source)


    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ('profileMemoId', 'profileMemoWasCached')  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        profileMemoId: CallId  #241 (line in Coconut source)
        profileMemoWasCached: bool  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profileMemoId, profileMemoWasCached,) = _coconut.data_field_getters(2)  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profileMemoId', 'profileMemoWasCached'))  #241 (line in Coconut source)

class ProfileData(_coconut.typing.NamedTuple("ProfileData", [("profileFetches", '_coconut.typing.Sequence[ProfileFetch]'), ("profileLabelHits", 'int'), ("profileMemos", '_coconut.typing.Sequence[ProfileMemo]'), ("profileTime", 'Microseconds')])):  #248 (line in Coconut source)
    """
    data ProfileData
    -- what happened under a label: the time doesn't include the labels inside of it
    """  #257 (line in Coconut source)


    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('profileFetches', 'profileLabelHits', 'profileMemos', 'profileTime')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        profileFetches: _coconut.typing.Sequence[ProfileFetch]  #248 (line in Coconut source)
        profileLabelHits: int  #248 (line in Coconut source)
        profileMemos: _coconut.typing.Sequence[ProfileMemo]  #248 (line in Coconut source)
        profileTime: Microseconds  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profileFetches, profileLabelHits, profileMemos, profileTime,) = _coconut.data_field_getters(4)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    def __new__(cls,  #248 (line in Coconut source)
        profileFetches: _coconut.typing.Sequence[ProfileFetch]=(),  #249 (line in Coconut source)
        profileLabelHits: int=0,  #250 (line in Coconut source)
        profileMemos: _coconut.typing.Sequence[ProfileMemo]=(),  #251 (line in Coconut source)
        profileTime: Microseconds=0):  #252 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (profileFetches, profileLabelHits, profileMemos, profileTime))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #248 (line in Coconut source)
        _field_defaults = {"profileFetches": __new__.__defaults__[0], "profileLabelHits": __new__.__defaults__[1], "profileMemos": __new__.__defaults__[2], "profileTime": __new__.__defaults__[3]}  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profileFetches', 'profileLabelHits', 'profileMemos', 'profileTime'))  #248 (line in Coconut source)

emptyProfileData: ProfileData = ProfileData()  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)


class Profile(_coconut.typing.NamedTuple("Profile", [("profile", 'frozendict[ProfileKey, ProfileData]'), ("profileTree", 'frozendict[(_coconut.typing.Tuple[ProfileLabel, ProfileKey]), ProfileKey]'), ("profileNextKey", 'ProfileKey')])):  #263 (line in Coconut source)
    """
    data Profile
    -- the data for each key, and the key that each label has inside of another
    """  #271 (line in Coconut source)


#: with only MAIN, whose key is 0
    __slots__ = ()  #263 (line in Coconut source)
    _coconut_is_data = True  #263 (line in Coconut source)
    __match_args__ = ('profile', 'profileTree', 'profileNextKey')  #263 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #263 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #263 (line in Coconut source)
    def __eq__(self, other):  #263 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #263 (line in Coconut source)
    def __hash__(self):  #263 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #263 (line in Coconut source)
    if not TYPE_CHECKING:  #263 (line in Coconut source)
        profile: frozendict[ProfileKey, ProfileData]  #263 (line in Coconut source)
        profileTree: frozendict[(_coconut.typing.Tuple[ProfileLabel, ProfileKey]), ProfileKey]  #263 (line in Coconut source)
        profileNextKey: ProfileKey  #263 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #263 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #263 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #263 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #263 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #263 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profile, profileTree, profileNextKey,) = _coconut.data_field_getters(3)  #263 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #263 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profile', 'profileTree', 'profileNextKey'))  #263 (line in Coconut source)

emptyProfile: Profile = Profile(frozendict(), frozendict({("MAIN", 0): 0}), 1)  #275 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #275 (line in Coconut source)


__all__ = [  #278 (line in Coconut source)
    "Microseconds",  #279 (line in Coconut source)
    "Timestamp",  #280 (line in Coconut source)
    "CallId",  #281 (line in Coconut source)
    "getTimestamp",  #282 (line in Coconut source)
    "DataSourceStats",  #283 (line in Coconut source)
    "FetchStats",  #284 (line in Coconut source)
    "FetchBatch",  #285 (line in Coconut source)
    "FetchCall",  #286 (line in Coconut source)
    "MemoCall",  #287 (line in Coconut source)
    "FetchWait",  #288 (line in Coconut source)
    "FetchDataSourceStats",  #289 (line in Coconut source)
    "Stats",  #290 (line in Coconut source)
    "emptyStats",  #291 (line in Coconut source)
    "numFetches",  #292 (line in Coconut source)
    "aggregateFetchBatches",  #293 (line in Coconut source)
    "ppStats",  #294 (line in Coconut source)
    "ppFetchStats",  #295 (line in Coconut source)
    "ProfileLabel",  #296 (line in Coconut source)
    "ProfileKey",  #297 (line in Coconut source)
    "ProfileFetch",  #298 (line in Coconut source)
    "ProfileMemo",  #299 (line in Coconut source)
    "ProfileData",  #300 (line in Coconut source)
    "emptyProfileData",  #301 (line in Coconut source)
    "Profile",  #302 (line in Coconut source)
    "emptyProfile"]  #303 (line in Coconut source)
