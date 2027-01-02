#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1281b288

# Compiled with Coconut version 3.4.0-post_dev144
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



import time as _time  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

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


class DataSourceStats(_coconut.NamedTuple("DataSourceStats", [("stats", 'T.Any')])):  #33 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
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

    if TYPE_CHECKING:  #79 (line in Coconut source)
        def __toJSON__(self: FetchStats) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #79 (line in Coconut source)
                if _coconut.isinstance(self, FetchBatch) or _coconut.isinstance(self, FetchCall) or _coconut.isinstance(self, MemoCall) or _coconut.isinstance(self, FetchWait) or _coconut.isinstance(self, FetchDataSourceStats):  #79 (line in Coconut source)
                    pass  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #79 (line in Coconut source)
            if _coconut.isinstance(self, FetchBatch):  #82 (line in Coconut source)
                _coconut_case_source_0 = self.fetchDataSource  #84 (line in Coconut source)
                size = self.fetchBatchSize  #84 (line in Coconut source)
                start = self.fetchStart  #84 (line in Coconut source)
                _coconut_case_duration_0 = self.fetchDuration  #84 (line in Coconut source)
                failures = self.fetchFailures  #84 (line in Coconut source)
                ignored = self.fetchIgnoredFailures  #84 (line in Coconut source)
                _coconut_case_bid_0 = self.fetchBatchId  #84 (line in Coconut source)
                ids = self.fetchIds  #84 (line in Coconut source)
                return {"type": "FetchStats",  #84 (line in Coconut source)
                    "datasource": _coconut_case_source_0,  #85 (line in Coconut source)
                    "fetches": size,  #86 (line in Coconut source)
                    "start": start,  #87 (line in Coconut source)
                    "duration": _coconut_case_duration_0,  #88 (line in Coconut source)
                    "failures": failures,  #89 (line in Coconut source)
                    "ignoredFailures": ignored,  #90 (line in Coconut source)
                    "batchid": _coconut_case_bid_0,  #91 (line in Coconut source)
                    "fetchids": list(ids)}  #92 (line in Coconut source)
            if _coconut.isinstance(self, FetchCall):  #94 (line in Coconut source)
                req = self.fetchReq  #95 (line in Coconut source)
                stack = self.fetchStack  #95 (line in Coconut source)
                fid = self.fetchStatId  #95 (line in Coconut source)
                return {"type": "FetchCall",  #95 (line in Coconut source)
                    "request": req,  #96 (line in Coconut source)
                    "stack": list(stack),  #97 (line in Coconut source)
                    "fetchid": fid}  #98 (line in Coconut source)
            if _coconut.isinstance(self, MemoCall):  #100 (line in Coconut source)
                cid = self.memoStatId  #100 (line in Coconut source)
                return {"type": "MemoCall", "callid": cid}  #100 (line in Coconut source)
            if _coconut.isinstance(self, FetchWait):  #101 (line in Coconut source)
                _coconut_case_duration_1 = self.fetchWaitDuration  #101 (line in Coconut source)
                return {"type": "FetchWait", "duration": _coconut_case_duration_1}  #101 (line in Coconut source)
            if _coconut.isinstance(self, FetchDataSourceStats):  #102 (line in Coconut source)
                _coconut_case_source_1 = self.fetchDsStatsDataSource  #103 (line in Coconut source)
                stats = self.fetchDsStatsStats  #103 (line in Coconut source)
                _coconut_case_bid_1 = self.fetchDsBatchId  #103 (line in Coconut source)
                return {"type": "FetchDataSourceStats",  #103 (line in Coconut source)
                    "datasource": _coconut_case_source_1,  #104 (line in Coconut source)
                    "stats": toJSON(stats.stats),  #105 (line in Coconut source)
                    "batchid": _coconut_case_bid_1}  #106 (line in Coconut source)


            raise _coconut.NotImplementedError  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'T.Any'}, classdict=_coconut.locals())  #79 (line in Coconut source)
        def __toJSON__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #79 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #79 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            if not _coconut_match_check_0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, FetchBatch):  #81 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FetchBatch and _coconut.len(_coconut_match_temp_0) == 8 else _coconut_match_data_fields(_coconut_match_temp_0, FetchBatch, 'FetchBatch', 8)  #81 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_source = _coconut_match_temp_1[0]  #81 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_1[1]  #81 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_1[2]  #81 (line in Coconut source)
                            _coconut_match_set_name_duration = _coconut_match_temp_1[3]  #81 (line in Coconut source)
                            _coconut_match_set_name_failures = _coconut_match_temp_1[4]  #81 (line in Coconut source)
                            _coconut_match_set_name_ignored = _coconut_match_temp_1[5]  #81 (line in Coconut source)
                            _coconut_match_set_name_bid = _coconut_match_temp_1[6]  #81 (line in Coconut source)
                            _coconut_match_set_name_ids = _coconut_match_temp_1[7]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    source = _coconut_match_set_name_source  #81 (line in Coconut source)
                    size = _coconut_match_set_name_size  #81 (line in Coconut source)
                    start = _coconut_match_set_name_start  #81 (line in Coconut source)
                    duration = _coconut_match_set_name_duration  #81 (line in Coconut source)
                    failures = _coconut_match_set_name_failures  #81 (line in Coconut source)
                    ignored = _coconut_match_set_name_ignored  #81 (line in Coconut source)
                    bid = _coconut_match_set_name_bid  #81 (line in Coconut source)
                    ids = _coconut_match_set_name_ids  #81 (line in Coconut source)

                    return {"type": "FetchStats",  #84 (line in Coconut source)
                        "datasource": source,  #85 (line in Coconut source)
                        "fetches": size,  #86 (line in Coconut source)
                        "start": start,  #87 (line in Coconut source)
                        "duration": duration,  #88 (line in Coconut source)
                        "failures": failures,  #89 (line in Coconut source)
                        "ignoredFailures": ignored,  #90 (line in Coconut source)
                        "batchid": bid,  #91 (line in Coconut source)
                        "fetchids": list(ids)}  #92 (line in Coconut source)

            if not _coconut_match_check_0:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, FetchCall):  #94 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FetchCall and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, FetchCall, 'FetchCall', 3)  #94 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_req = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                            _coconut_match_set_name_stack = _coconut_match_temp_3[1]  #94 (line in Coconut source)
                            _coconut_match_set_name_fid = _coconut_match_temp_3[2]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    req = _coconut_match_set_name_req  #94 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #94 (line in Coconut source)
                    fid = _coconut_match_set_name_fid  #94 (line in Coconut source)

                    return {"type": "FetchCall",  #95 (line in Coconut source)
                        "request": req,  #96 (line in Coconut source)
                        "stack": list(stack),  #97 (line in Coconut source)
                        "fetchid": fid}  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, MemoCall):  #100 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MemoCall and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, MemoCall, 'MemoCall', 1)  #100 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_cid = _coconut_match_temp_5[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    cid = _coconut_match_set_name_cid  #100 (line in Coconut source)

                    return {"type": "MemoCall", "callid": cid}  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, FetchWait):  #101 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is FetchWait and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, FetchWait, 'FetchWait', 3)  #101 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #101 (line in Coconut source)
                            _coconut_match_set_name_duration = _coconut_match_temp_7[2]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    duration = _coconut_match_set_name_duration  #101 (line in Coconut source)

                    return {"type": "FetchWait", "duration": duration}  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, FetchDataSourceStats):  #102 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FetchDataSourceStats and _coconut.len(_coconut_match_temp_8) == 4 else _coconut_match_data_fields(_coconut_match_temp_8, FetchDataSourceStats, 'FetchDataSourceStats', 4)  #102 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #102 (line in Coconut source)
                            _coconut_match_set_name_source = _coconut_match_temp_9[1]  #102 (line in Coconut source)
                            _coconut_match_set_name_stats = _coconut_match_temp_9[2]  #102 (line in Coconut source)
                            _coconut_match_set_name_bid = _coconut_match_temp_9[3]  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                if _coconut_match_check_0:  #102 (line in Coconut source)
                    source = _coconut_match_set_name_source  #102 (line in Coconut source)
                    stats = _coconut_match_set_name_stats  #102 (line in Coconut source)
                    bid = _coconut_match_set_name_bid  #102 (line in Coconut source)

                    return {"type": "FetchDataSourceStats",  #103 (line in Coconut source)
                        "datasource": source,  #104 (line in Coconut source)
                        "stats": toJSON(stats.stats),  #105 (line in Coconut source)
                        "batchid": bid}  #106 (line in Coconut source)



            if _coconut_match_check_0 is False:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toJSON__', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FetchStats = _coconut.class_named(_coconut_py_str('FetchStats'))(_coconut_union_FetchStats)  #42 (line in Coconut source)
class FetchBatch(_coconut_union_FetchStats, _coconut.NamedTuple("FetchBatch", [("fetchDataSource", 'str'), ("fetchBatchSize", 'int'), ("fetchStart", 'Timestamp'), ("fetchDuration", 'Microseconds'), ("fetchFailures", 'int'), ("fetchIgnoredFailures", 'int'), ("fetchBatchId", 'int'), ("fetchIds", '_coconut.typing.Sequence[CallId]')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('fetchDataSource', 'fetchBatchSize', 'fetchStart', 'fetchDuration', 'fetchFailures', 'fetchIgnoredFailures', 'fetchBatchId', 'fetchIds')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        fetchDataSource: str  #51 (line in Coconut source)
        fetchBatchSize: int  #51 (line in Coconut source)
        fetchStart: Timestamp  #51 (line in Coconut source)
        fetchDuration: Microseconds  #51 (line in Coconut source)
        fetchFailures: int  #51 (line in Coconut source)
        fetchIgnoredFailures: int  #51 (line in Coconut source)
        fetchBatchId: int  #51 (line in Coconut source)
        fetchIds: _coconut.typing.Sequence[CallId]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchDataSource, fetchBatchSize, fetchStart, fetchDuration, fetchFailures, fetchIgnoredFailures, fetchBatchId, fetchIds,) = _coconut.data_field_getters(8)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchDataSource', 'fetchBatchSize', 'fetchStart', 'fetchDuration', 'fetchFailures', 'fetchIgnoredFailures', 'fetchBatchId', 'fetchIds'))  #51 (line in Coconut source)

class FetchCall(_coconut_union_FetchStats, _coconut.NamedTuple("FetchCall", [("fetchReq", 'str'), ("fetchStack", '_coconut.typing.Sequence[str]'), ("fetchStatId", 'CallId')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('fetchReq', 'fetchStack', 'fetchStatId')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        fetchReq: str  #62 (line in Coconut source)
        fetchStack: _coconut.typing.Sequence[str]  #62 (line in Coconut source)
        fetchStatId: CallId  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchReq, fetchStack, fetchStatId,) = _coconut.data_field_getters(3)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchReq', 'fetchStack', 'fetchStatId'))  #62 (line in Coconut source)
class MemoCall(_coconut_union_FetchStats, _coconut.NamedTuple("MemoCall", [("memoStatId", 'CallId')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('memoStatId',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        memoStatId: CallId  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (memoStatId,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('memoStatId',))  #63 (line in Coconut source)

class FetchWait(_coconut_union_FetchStats, _coconut.NamedTuple("FetchWait", [("fetchWaitReqs", 'T.Mapping[str, int]'), ("fetchWaitStart", 'Timestamp'), ("fetchWaitDuration", 'Microseconds')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('fetchWaitReqs', 'fetchWaitStart', 'fetchWaitDuration')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        fetchWaitReqs: T.Mapping[str, int]  #65 (line in Coconut source)
        fetchWaitStart: Timestamp  #65 (line in Coconut source)
        fetchWaitDuration: Microseconds  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchWaitReqs, fetchWaitStart, fetchWaitDuration,) = _coconut.data_field_getters(3)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchWaitReqs', 'fetchWaitStart', 'fetchWaitDuration'))  #65 (line in Coconut source)

class FetchDataSourceStats(_coconut_union_FetchStats, _coconut.NamedTuple("FetchDataSourceStats", [("fetchDsStatsCallId", 'CallId'), ("fetchDsStatsDataSource", 'str'), ("fetchDsStatsStats", 'DataSourceStats'), ("fetchDsBatchId", 'int')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('fetchDsStatsCallId', 'fetchDsStatsDataSource', 'fetchDsStatsStats', 'fetchDsBatchId')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        fetchDsStatsCallId: CallId  #71 (line in Coconut source)
        fetchDsStatsDataSource: str  #71 (line in Coconut source)
        fetchDsStatsStats: DataSourceStats  #71 (line in Coconut source)
        fetchDsBatchId: int  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetchDsStatsCallId, fetchDsStatsDataSource, fetchDsStatsStats, fetchDsBatchId,) = _coconut.data_field_getters(4)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetchDsStatsCallId', 'fetchDsStatsDataSource', 'fetchDsStatsStats', 'fetchDsBatchId'))  #71 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    FetchStats: _coconut.typing.TypeAlias = FetchBatch | FetchCall | MemoCall | FetchWait | FetchDataSourceStats  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_FetchStats.__union_variants__ = (FetchBatch, FetchCall, MemoCall, FetchWait, FetchDataSourceStats)  #42 (line in Coconut source)
    _coconut_union_FetchStats.__union__ = _coconut_union_FetchStats  #42 (line in Coconut source)
    FetchStats = _coconut_union_FetchStats  #42 (line in Coconut source)

class Stats(_coconut.NamedTuple("Stats", [("fetches", '_coconut.typing.Sequence[FetchStats]')])):  #110 (line in Coconut source)
    """
    newtype Stats = Stats [FetchStats]
    -- what has happened, latest first
    """  #114 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('fetches',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        fetches: _coconut.typing.Sequence[FetchStats]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fetches,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)

    @staticmethod  #115 (line in Coconut source)
    def __mempty__() -> Stats:  #116 (line in Coconut source)
        return emptyStats  #116 (line in Coconut source)


    def __mappend__(self, other: Stats) -> Stats:  #118 (line in Coconut source)
        return Stats([*self.fetches, *other.fetches])  #118 (line in Coconut source)


    #: when nothing has happened yet

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fetches',))  #118 (line in Coconut source)

emptyStats: Stats = Stats([])  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


def numFetches(stats: Stats) -> int:  #125 (line in Coconut source)
    """
    numFetches :: Stats -> Int
    -- how many things were fetched
    """  #129 (line in Coconut source)
    return sum((b.fetchBatchSize for b in _batches(stats)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numFetches)  #125 (line in Coconut source)


def _batches(stats: Stats) -> _coconut.typing.Sequence[FetchBatch]:  #133 (line in Coconut source)
    return [s for s in stats.fetches if (_coconut.isinstance)(s, FetchBatch)]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batches)  #133 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #138 (line in Coconut source)

def aggregateFetchBatches(func: _coconut.typing.Callable[[_coconut.typing.Sequence[FetchBatch]], _coconut_typevar_A_0], stats: Stats) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #138 (line in Coconut source)
    """
    aggregateFetchBatches :: ([FetchStats] -> a) -> Stats -> [a]
    -- what func makes of each batch, latest first. (A data source that fetches in
    --  the background can have statistics for each of a batch's requests.)
    """  #143 (line in Coconut source)
    _coconut_where_grouped_0 = (collectby)(((lambda _coconut_obj: _coconut_obj.fetchBatchId) if TYPE_CHECKING else _coconut.operator.attrgetter("fetchBatchId")), _batches(stats))  #145 (line in Coconut source)


    return [func(_coconut_where_grouped_0[bid]) for bid in sorted(_coconut_where_grouped_0, reverse=True)]  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(aggregateFetchBatches)  #138 (line in Coconut source)


if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def _started(s: FetchStats) -> Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])]:  #148 (line in Coconut source)
        """When something started, and when it ended."""  #148 (line in Coconut source)

        if _coconut.isinstance(s, FetchBatch):  #151 (line in Coconut source)
            _coconut_case_s_0 = s  #151 (line in Coconut source)
            return Just(  #151 (line in Coconut source)
                (_coconut_case_s_0.fetchStart, _coconut_case_s_0.fetchStart + _coconut_case_s_0.fetchDuration))  #152 (line in Coconut source)
        if _coconut.isinstance(s, FetchWait):  #154 (line in Coconut source)
            start = s.fetchWaitStart  #154 (line in Coconut source)
            duration = s.fetchWaitDuration  #154 (line in Coconut source)
            return Just((start, start + duration))  #154 (line in Coconut source)
        return nothing  #155 (line in Coconut source)


else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'FetchStats', "return": 'Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])]'})  #148 (line in Coconut source)
    def _started(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """When something started, and when it ended."""  #148 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_1:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #151 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_10, FetchBatch):  #151 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_10  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_1 = True  #151 (line in Coconut source)
            if _coconut_match_check_1:  #151 (line in Coconut source)
                s = _coconut_match_set_name_s  #151 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #151 (line in Coconut source)
                    (s.fetchStart, s.fetchStart + s.fetchDuration))  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, FetchWait):  #154 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is FetchWait and _coconut.len(_coconut_match_temp_11) == 3 else _coconut_match_data_fields(_coconut_match_temp_11, FetchWait, 'FetchWait', 3)  #154 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_12[1]  #154 (line in Coconut source)
                        _coconut_match_set_name_duration = _coconut_match_temp_12[2]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_match_check_1:  #154 (line in Coconut source)
                start = _coconut_match_set_name_start  #154 (line in Coconut source)
                duration = _coconut_match_set_name_duration  #154 (line in Coconut source)

                return _coconut_tail_call_of(Just)((start, start + duration))  #154 (line in Coconut source)

        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)

                return nothing  #155 (line in Coconut source)



        if _coconut_match_check_1 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _started', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




_DASHES = 50  #158 (line in Coconut source)


def ppStats(stats: Stats) -> str:  #161 (line in Coconut source)
    """
    ppStats :: Stats -> String
    -- a line for each batch of fetches (* while it was going) and for each time
    --  that there was nothing to do but wait (.), first to last
    """  #166 (line in Coconut source)
    shown = [  #167 (line in Coconut source)
        s for s in reversed(stats.fetches)  #168 (line in Coconut source)
        if (_coconut.isinstance)(s, (FetchBatch, FetchWait, FetchDataSourceStats))]  #169 (line in Coconut source)
    times = [*catMaybes([_started(s) for s in shown]),]  #171 (line in Coconut source)
    first = min((start for start, _ in times), default=0)  #172 (line in Coconut source)
    dash = (max((end for _, end in times), default=0) - first) // _DASHES  #173 (line in Coconut source)
    return "\n".join(  #174 (line in Coconut source)
        [f"[{_timeline(s, first, dash)}] {i} - {ppFetchStats(s)}"  #175 (line in Coconut source)
        for i, s in enumerate(shown, 1)])  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppStats)  #161 (line in Coconut source)


def _timeline(s: FetchStats, first: Timestamp, dash: Microseconds) -> str:  #180 (line in Coconut source)
    return "".join(  #180 (line in Coconut source)
        [_symbol(s) if _wasRunning(  #181 (line in Coconut source)
            _started(s), first + t * dash, first + (t + 1) * dash  #182 (line in Coconut source)
        ) else "-"  #183 (line in Coconut source)
        for t in range(_DASHES)])  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timeline)  #180 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    def _wasRunning(times: Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])], t1: Timestamp, t2: Timestamp) -> bool:  #188 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        if _coconut.isinstance(times, Just) and _coconut.bool():  #190 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(times))[0]  #190 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #190 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #190 (line in Coconut source)
            start = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #190 (line in Coconut source)
            end = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #190 (line in Coconut source)
            return end >= t1 and start < t2  #190 (line in Coconut source)
        return False  #191 (line in Coconut source)


else:  #188 (line in Coconut source)
    @_coconut_match_params('1 times, t1, t2', {"times": 'Maybe[(_coconut.typing.Tuple[Timestamp, Timestamp])]', "t1": 'Timestamp', "t2": 'Timestamp', "return": 'bool'})  #188 (line in Coconut source)
    def _wasRunning(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #188 (line in Coconut source)
        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #190 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #190 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    _coconut_match_set_name_t1 = _coconut_match_temp_14  #190 (line in Coconut source)
                    _coconut_match_set_name_t2 = _coconut_match_temp_15  #190 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #190 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16[0]  #190 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #190 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_17[0]  #190 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_17[1]  #190 (line in Coconut source)
                            if not _coconut_match_kwargs:  #190 (line in Coconut source)
                                _coconut_match_check_2 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #190 (line in Coconut source)
                        _coconut_match_check_2 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                start = _coconut_match_set_name_start  #190 (line in Coconut source)
                end = _coconut_match_set_name_end  #190 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #190 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #190 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #190 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((start, end)), t1, t2)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)

                return end >= t1 and start < t2  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 3:  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)

                return False  #191 (line in Coconut source)



        if not _coconut_match_check_2:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wasRunning', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #188 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    def _symbol(s: FetchStats) -> str:  #194 (line in Coconut source)

        if _coconut.isinstance(s, FetchBatch):  #196 (line in Coconut source)
            return "*"  #196 (line in Coconut source)
        if _coconut.isinstance(s, FetchWait):  #197 (line in Coconut source)
            return "."  #197 (line in Coconut source)
        return "?"  #198 (line in Coconut source)


else:  #194 (line in Coconut source)
    @_coconut_match_params('1 s', {"s": 'FetchStats', "return": 'str'})  #194 (line in Coconut source)
    def _symbol(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        if not _coconut_match_check_3:  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], FetchBatch):  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_3 = True  #196 (line in Coconut source)
            if _coconut_match_check_3:  #196 (line in Coconut source)

                return "*"  #196 (line in Coconut source)

        if not _coconut_match_check_3:  #197 (line in Coconut source)
            if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], FetchWait):  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_3 = True  #197 (line in Coconut source)
            if _coconut_match_check_3:  #197 (line in Coconut source)

                return "."  #197 (line in Coconut source)

        if not _coconut_match_check_3:  #198 (line in Coconut source)
            if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_3 = True  #198 (line in Coconut source)
            if _coconut_match_check_3:  #198 (line in Coconut source)

                return "?"  #198 (line in Coconut source)



        if _coconut_match_check_3 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _symbol', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    def ppFetchStats(s: FetchStats) -> str:  #201 (line in Coconut source)
        """
    ppFetchStats :: FetchStats -> String
    """  #201 (line in Coconut source)

        if _coconut.isinstance(s, FetchBatch):  #206 (line in Coconut source)
            _coconut_case_s_1 = s  #206 (line in Coconut source)
            return (f"{_coconut_case_s_1.fetchDataSource}: {_coconut_case_s_1.fetchBatchSize} fetches "  #207 (line in Coconut source)
                + f"({_coconut_case_s_1.fetchDuration / 1000:.2f}ms, {_coconut_case_s_1.fetchFailures} failures)")  #208 (line in Coconut source)
        if _coconut.isinstance(s, FetchCall):  #210 (line in Coconut source)
            req = s.fetchReq  #210 (line in Coconut source)
            stack = s.fetchStack  #210 (line in Coconut source)
            return show(req) + "\n" + show(list(stack))  #210 (line in Coconut source)
        if _coconut.isinstance(s, MemoCall):  #211 (line in Coconut source)
            return ""  #211 (line in Coconut source)
        if _coconut.isinstance(s, FetchWait):  #212 (line in Coconut source)
            reqs = s.fetchWaitReqs  #212 (line in Coconut source)
            duration = s.fetchWaitDuration  #212 (line in Coconut source)
            return f"{_blockedOn(reqs)} ({duration / 1000:.2f}ms)"  #212 (line in Coconut source)
        if _coconut.isinstance(s, FetchDataSourceStats):  #213 (line in Coconut source)
            source = s.fetchDsStatsDataSource  #213 (line in Coconut source)
            stats = s.fetchDsStatsStats  #213 (line in Coconut source)
            return f"{source} (stats): {show(stats)}"  #213 (line in Coconut source)


        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'FetchStats', "return": 'str'})  #201 (line in Coconut source)
    def ppFetchStats(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """
    ppFetchStats :: FetchStats -> String
    """  #201 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_4:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #206 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_18, FetchBatch):  #206 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_18  #206 (line in Coconut source)
                    if not _coconut_match_kwargs:  #206 (line in Coconut source)
                        _coconut_match_check_4 = True  #206 (line in Coconut source)
            if _coconut_match_check_4:  #206 (line in Coconut source)
                s = _coconut_match_set_name_s  #206 (line in Coconut source)

                return (f"{s.fetchDataSource}: {s.fetchBatchSize} fetches "  #207 (line in Coconut source)
                    + f"({s.fetchDuration / 1000:.2f}ms, {s.fetchFailures} failures)")  #208 (line in Coconut source)

        if not _coconut_match_check_4:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #210 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, FetchCall):  #210 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is FetchCall and _coconut.len(_coconut_match_temp_19) == 3 else _coconut_match_data_fields(_coconut_match_temp_19, FetchCall, 'FetchCall', 3)  #210 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #210 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_20[0]  #210 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_20[1]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_4 = True  #210 (line in Coconut source)
            if _coconut_match_check_4:  #210 (line in Coconut source)
                req = _coconut_match_set_name_req  #210 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #210 (line in Coconut source)

                return show(req) + "\n" + show(list(stack))  #210 (line in Coconut source)

        if not _coconut_match_check_4:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #211 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, MemoCall):  #211 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is MemoCall and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, MemoCall, 'MemoCall', 1)  #211 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_4 = True  #211 (line in Coconut source)
            if _coconut_match_check_4:  #211 (line in Coconut source)

                return ""  #211 (line in Coconut source)

        if not _coconut_match_check_4:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, FetchWait):  #212 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is FetchWait and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, FetchWait, 'FetchWait', 3)  #212 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_reqs = _coconut_match_temp_24[0]  #212 (line in Coconut source)
                        _coconut_match_set_name_duration = _coconut_match_temp_24[2]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_4 = True  #212 (line in Coconut source)
            if _coconut_match_check_4:  #212 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #212 (line in Coconut source)
                duration = _coconut_match_set_name_duration  #212 (line in Coconut source)

                return f"{_blockedOn(reqs)} ({duration / 1000:.2f}ms)"  #212 (line in Coconut source)

        if not _coconut_match_check_4:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, FetchDataSourceStats):  #213 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is FetchDataSourceStats and _coconut.len(_coconut_match_temp_25) == 4 else _coconut_match_data_fields(_coconut_match_temp_25, FetchDataSourceStats, 'FetchDataSourceStats', 4)  #213 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_source = _coconut_match_temp_26[1]  #213 (line in Coconut source)
                        _coconut_match_set_name_stats = _coconut_match_temp_26[2]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_4 = True  #213 (line in Coconut source)
            if _coconut_match_check_4:  #213 (line in Coconut source)
                source = _coconut_match_set_name_source  #213 (line in Coconut source)
                stats = _coconut_match_set_name_stats  #213 (line in Coconut source)

                return f"{source} (stats): {show(stats)}"  #213 (line in Coconut source)



        if _coconut_match_check_4 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ppFetchStats', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




if TYPE_CHECKING:  #216 (line in Coconut source)
    def _blockedOn(reqs: T.Mapping[str, int]) -> str:  #216 (line in Coconut source)

        if not reqs:  #218 (line in Coconut source)
            return "unexpected: Blocked on nothing"  #218 (line in Coconut source)
        if len(reqs) <= 2:  #219 (line in Coconut source)
            return "Blocked on " + ",".join(  #219 (line in Coconut source)
                [f"{source} ({n} reqs)" for source, n in reqs.items()])  #220 (line in Coconut source)
        return f"Blocked on {len(reqs)} sources ({sum(reqs.values())} reqs)"  #222 (line in Coconut source)


# Profiles:

#: what withLabel names a computation
else:  #216 (line in Coconut source)
    @_coconut_match_params('0 reqs', {"reqs": 'T.Mapping[str, int]', "return": 'str'})  #216 (line in Coconut source)
    def _blockedOn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_5:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("reqs" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reqs")  #218 (line in Coconut source)
                _coconut_match_set_name_reqs = _coconut_match_temp_27  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_5 = True  #218 (line in Coconut source)
            if _coconut_match_check_5:  #218 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #218 (line in Coconut source)
                if not reqs:  #218 (line in Coconut source)

                    return "unexpected: Blocked on nothing"  #218 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut_match_check_5 = False  #218 (line in Coconut source)

        if not _coconut_match_check_5:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("reqs" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reqs")  #219 (line in Coconut source)
                _coconut_match_set_name_reqs = _coconut_match_temp_28  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_5 = True  #219 (line in Coconut source)
            if _coconut_match_check_5:  #219 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #219 (line in Coconut source)
                if len(reqs) <= 2:  #219 (line in Coconut source)

                    return "Blocked on " + ",".join(  #219 (line in Coconut source)
                        [f"{source} ({n} reqs)" for source, n in reqs.items()])  #220 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_5 = False  #219 (line in Coconut source)

        if not _coconut_match_check_5:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("reqs" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("reqs")  #222 (line in Coconut source)
                _coconut_match_set_name_reqs = _coconut_match_temp_29  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_5 = True  #222 (line in Coconut source)
            if _coconut_match_check_5:  #222 (line in Coconut source)
                reqs = _coconut_match_set_name_reqs  #222 (line in Coconut source)

                return f"Blocked on {len(reqs)} sources ({sum(reqs.values())} reqs)"  #222 (line in Coconut source)






        if _coconut_match_check_5 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _blockedOn', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




if TYPE_CHECKING:  #228 (line in Coconut source)
    ProfileLabel = _coconut.TypeAliasType("ProfileLabel", 'str')  # type: _coconut.typing.TypeAlias  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    ProfileLabel = _coconut_type_alias('ProfileLabel', 'str', _coconut.globals())  #228 (line in Coconut source)


#: what tells a label from the same one inside of others
if TYPE_CHECKING:  #231 (line in Coconut source)
    ProfileKey = _coconut.TypeAliasType("ProfileKey", 'int')  # type: _coconut.typing.TypeAlias  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    ProfileKey = _coconut_type_alias('ProfileKey', 'int', _coconut.globals())  #231 (line in Coconut source)



class ProfileFetch(_coconut.NamedTuple("ProfileFetch", [("profileFetchFetchId", 'CallId'), ("profileFetchMemoId", 'CallId'), ("profileFetchWasCached", 'bool')])):  #234 (line in Coconut source)
    """
    data ProfileFetch
    -- a request that a computation made, and the memoized computation it was in (or -1)
    """  #242 (line in Coconut source)


    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('profileFetchFetchId', 'profileFetchMemoId', 'profileFetchWasCached')  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        profileFetchFetchId: CallId  #234 (line in Coconut source)
        profileFetchMemoId: CallId  #234 (line in Coconut source)
        profileFetchWasCached: bool  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profileFetchFetchId, profileFetchMemoId, profileFetchWasCached,) = _coconut.data_field_getters(3)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profileFetchFetchId', 'profileFetchMemoId', 'profileFetchWasCached'))  #234 (line in Coconut source)

class ProfileMemo(_coconut.NamedTuple("ProfileMemo", [("profileMemoId", 'CallId'), ("profileMemoWasCached", 'bool')])):  #245 (line in Coconut source)
    """
    data ProfileMemo
    -- a memoized computation that a computation used
    """  #249 (line in Coconut source)


    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('profileMemoId', 'profileMemoWasCached')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        profileMemoId: CallId  #245 (line in Coconut source)
        profileMemoWasCached: bool  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profileMemoId, profileMemoWasCached,) = _coconut.data_field_getters(2)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profileMemoId', 'profileMemoWasCached'))  #245 (line in Coconut source)

class ProfileData(_coconut.NamedTuple("ProfileData", [("profileFetches", '_coconut.typing.Sequence[ProfileFetch]'), ("profileLabelHits", 'int'), ("profileMemos", '_coconut.typing.Sequence[ProfileMemo]'), ("profileTime", 'Microseconds')])):  #252 (line in Coconut source)
    """
    data ProfileData
    -- what happened under a label: the time doesn't include the labels inside of it
    """  #261 (line in Coconut source)


    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('profileFetches', 'profileLabelHits', 'profileMemos', 'profileTime')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        profileFetches: _coconut.typing.Sequence[ProfileFetch]  #252 (line in Coconut source)
        profileLabelHits: int  #252 (line in Coconut source)
        profileMemos: _coconut.typing.Sequence[ProfileMemo]  #252 (line in Coconut source)
        profileTime: Microseconds  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profileFetches, profileLabelHits, profileMemos, profileTime,) = _coconut.data_field_getters(4)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    def __new__(cls,  #252 (line in Coconut source)
        profileFetches: _coconut.typing.Sequence[ProfileFetch]=(),  #253 (line in Coconut source)
        profileLabelHits: int=0,  #254 (line in Coconut source)
        profileMemos: _coconut.typing.Sequence[ProfileMemo]=(),  #255 (line in Coconut source)
        profileTime: Microseconds=0):  #256 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (profileFetches, profileLabelHits, profileMemos, profileTime))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #252 (line in Coconut source)
        _field_defaults = {"profileFetches": __new__.__defaults__[0], "profileLabelHits": __new__.__defaults__[1], "profileMemos": __new__.__defaults__[2], "profileTime": __new__.__defaults__[3]}  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profileFetches', 'profileLabelHits', 'profileMemos', 'profileTime'))  #252 (line in Coconut source)

emptyProfileData: ProfileData = ProfileData()  #264 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


class Profile(_coconut.NamedTuple("Profile", [("profile", 'frozendict[ProfileKey, ProfileData]'), ("profileTree", 'frozendict[(_coconut.typing.Tuple[ProfileLabel, ProfileKey]), ProfileKey]'), ("profileNextKey", 'ProfileKey')])):  #267 (line in Coconut source)
    """
    data Profile
    -- the data for each key, and the key that each label has inside of another
    """  #275 (line in Coconut source)


    #: with only MAIN, whose key is 0
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('profile', 'profileTree', 'profileNextKey')  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        profile: frozendict[ProfileKey, ProfileData]  #267 (line in Coconut source)
        profileTree: frozendict[(_coconut.typing.Tuple[ProfileLabel, ProfileKey]), ProfileKey]  #267 (line in Coconut source)
        profileNextKey: ProfileKey  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profile, profileTree, profileNextKey,) = _coconut.data_field_getters(3)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profile', 'profileTree', 'profileNextKey'))  #267 (line in Coconut source)

emptyProfile: Profile = Profile(frozendict(), frozendict({("MAIN", 0): 0}), 1)  #279 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #279 (line in Coconut source)


__all__ = [  #282 (line in Coconut source)
    "Microseconds",  #283 (line in Coconut source)
    "Timestamp",  #284 (line in Coconut source)
    "CallId",  #285 (line in Coconut source)
    "getTimestamp",  #286 (line in Coconut source)
    "DataSourceStats",  #287 (line in Coconut source)
    "FetchStats",  #288 (line in Coconut source)
    "FetchBatch",  #289 (line in Coconut source)
    "FetchCall",  #290 (line in Coconut source)
    "MemoCall",  #291 (line in Coconut source)
    "FetchWait",  #292 (line in Coconut source)
    "FetchDataSourceStats",  #293 (line in Coconut source)
    "Stats",  #294 (line in Coconut source)
    "emptyStats",  #295 (line in Coconut source)
    "numFetches",  #296 (line in Coconut source)
    "aggregateFetchBatches",  #297 (line in Coconut source)
    "ppStats",  #298 (line in Coconut source)
    "ppFetchStats",  #299 (line in Coconut source)
    "ProfileLabel",  #300 (line in Coconut source)
    "ProfileKey",  #301 (line in Coconut source)
    "ProfileFetch",  #302 (line in Coconut source)
    "ProfileMemo",  #303 (line in Coconut source)
    "ProfileData",  #304 (line in Coconut source)
    "emptyProfileData",  #305 (line in Coconut source)
    "Profile",  #306 (line in Coconut source)
    "emptyProfile"]  #307 (line in Coconut source)
