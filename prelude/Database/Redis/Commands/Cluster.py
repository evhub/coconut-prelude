#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa7178505

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Cluster.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Cluster: a cluster's nodes, and which slots they have.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import CommandInfo  #10 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import Desc  #11 (line in Coconut source)
from prelude.Database.Redis.Commands.Keys import SortOrder  #11 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #12 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #12 (line in Coconut source)
from prelude.Database.Redis.Protocol import Bulk  #13 (line in Coconut source)
from prelude.Database.Redis.Protocol import Integer  #13 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #13 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #13 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #14 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #14 (line in Coconut source)
from prelude.Database.Redis.Types import enumerated  #14 (line in Coconut source)
from prelude.Database.Redis.Types import namedReplies  #14 (line in Coconut source)
from prelude.Database.Redis.Types import option  #14 (line in Coconut source)
from prelude.Database.Redis.Types import record  #14 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #14 (line in Coconut source)


#: inf :: RealFloat a => a
inf: float = float("inf")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)


class ClusterInfoResponse(_coconut.NamedTuple("ClusterInfoResponse", [("clusterInfoResponseState", 'ClusterInfoResponseState'), ("clusterInfoResponseSlotsAssigned", 'int'), ("clusterInfoResponseSlotsOK", 'int'), ("clusterInfoResponseSlotsPfail", 'int'), ("clusterInfoResponseSlotsFail", 'int'), ("clusterInfoResponseKnownNodes", 'int'), ("clusterInfoResponseSize", 'int'), ("clusterInfoResponseCurrentEpoch", 'int'), ("clusterInfoResponseMyEpoch", 'int'), ("clusterInfoResponseStatsMessagesSent", 'int'), ("clusterInfoResponseStatsMessagesReceived", 'int'), ("clusterInfoResponseTotalLinksBufferLimitExceeded", 'int'), ("clusterInfoResponseStatsMessagesPingSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPingReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPongSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPongReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMeetSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMeetReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesFailSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesFailReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthReqSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthReqReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthAckSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthAckReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesUpdateSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesUpdateReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMfstartSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMfstartReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesModuleSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesModuleReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishshardSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishshardReceived", 'Maybe[int]')])):  #23 (line in Coconut source)
    """
    data ClusterInfoResponse = ClusterInfoResponse {..}
    """  #61 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('clusterInfoResponseState', 'clusterInfoResponseSlotsAssigned', 'clusterInfoResponseSlotsOK', 'clusterInfoResponseSlotsPfail', 'clusterInfoResponseSlotsFail', 'clusterInfoResponseKnownNodes', 'clusterInfoResponseSize', 'clusterInfoResponseCurrentEpoch', 'clusterInfoResponseMyEpoch', 'clusterInfoResponseStatsMessagesSent', 'clusterInfoResponseStatsMessagesReceived', 'clusterInfoResponseTotalLinksBufferLimitExceeded', 'clusterInfoResponseStatsMessagesPingSent', 'clusterInfoResponseStatsMessagesPingReceived', 'clusterInfoResponseStatsMessagesPongSent', 'clusterInfoResponseStatsMessagesPongReceived', 'clusterInfoResponseStatsMessagesMeetSent', 'clusterInfoResponseStatsMessagesMeetReceived', 'clusterInfoResponseStatsMessagesFailSent', 'clusterInfoResponseStatsMessagesFailReceived', 'clusterInfoResponseStatsMessagesPublishSent', 'clusterInfoResponseStatsMessagesPublishReceived', 'clusterInfoResponseStatsMessagesAuthReqSent', 'clusterInfoResponseStatsMessagesAuthReqReceived', 'clusterInfoResponseStatsMessagesAuthAckSent', 'clusterInfoResponseStatsMessagesAuthAckReceived', 'clusterInfoResponseStatsMessagesUpdateSent', 'clusterInfoResponseStatsMessagesUpdateReceived', 'clusterInfoResponseStatsMessagesMfstartSent', 'clusterInfoResponseStatsMessagesMfstartReceived', 'clusterInfoResponseStatsMessagesModuleSent', 'clusterInfoResponseStatsMessagesModuleReceived', 'clusterInfoResponseStatsMessagesPublishshardSent', 'clusterInfoResponseStatsMessagesPublishshardReceived')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        clusterInfoResponseState: ClusterInfoResponseState  #23 (line in Coconut source)
        clusterInfoResponseSlotsAssigned: int  #23 (line in Coconut source)
        clusterInfoResponseSlotsOK: int  #23 (line in Coconut source)
        clusterInfoResponseSlotsPfail: int  #23 (line in Coconut source)
        clusterInfoResponseSlotsFail: int  #23 (line in Coconut source)
        clusterInfoResponseKnownNodes: int  #23 (line in Coconut source)
        clusterInfoResponseSize: int  #23 (line in Coconut source)
        clusterInfoResponseCurrentEpoch: int  #23 (line in Coconut source)
        clusterInfoResponseMyEpoch: int  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesSent: int  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesReceived: int  #23 (line in Coconut source)
        clusterInfoResponseTotalLinksBufferLimitExceeded: int  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPingSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPingReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPongSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPongReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesMeetSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesMeetReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesFailSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesFailReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPublishSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPublishReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesAuthReqSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesAuthReqReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesAuthAckSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesAuthAckReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesUpdateSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesUpdateReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesMfstartSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesMfstartReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesModuleSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesModuleReceived: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPublishshardSent: Maybe[int]  #23 (line in Coconut source)
        clusterInfoResponseStatsMessagesPublishshardReceived: Maybe[int]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterInfoResponseState, clusterInfoResponseSlotsAssigned, clusterInfoResponseSlotsOK, clusterInfoResponseSlotsPfail, clusterInfoResponseSlotsFail, clusterInfoResponseKnownNodes, clusterInfoResponseSize, clusterInfoResponseCurrentEpoch, clusterInfoResponseMyEpoch, clusterInfoResponseStatsMessagesSent, clusterInfoResponseStatsMessagesReceived, clusterInfoResponseTotalLinksBufferLimitExceeded, clusterInfoResponseStatsMessagesPingSent, clusterInfoResponseStatsMessagesPingReceived, clusterInfoResponseStatsMessagesPongSent, clusterInfoResponseStatsMessagesPongReceived, clusterInfoResponseStatsMessagesMeetSent, clusterInfoResponseStatsMessagesMeetReceived, clusterInfoResponseStatsMessagesFailSent, clusterInfoResponseStatsMessagesFailReceived, clusterInfoResponseStatsMessagesPublishSent, clusterInfoResponseStatsMessagesPublishReceived, clusterInfoResponseStatsMessagesAuthReqSent, clusterInfoResponseStatsMessagesAuthReqReceived, clusterInfoResponseStatsMessagesAuthAckSent, clusterInfoResponseStatsMessagesAuthAckReceived, clusterInfoResponseStatsMessagesUpdateSent, clusterInfoResponseStatsMessagesUpdateReceived, clusterInfoResponseStatsMessagesMfstartSent, clusterInfoResponseStatsMessagesMfstartReceived, clusterInfoResponseStatsMessagesModuleSent, clusterInfoResponseStatsMessagesModuleReceived, clusterInfoResponseStatsMessagesPublishshardSent, clusterInfoResponseStatsMessagesPublishshardReceived,) = _coconut.data_field_getters(34)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterInfoResponse]:  #64 (line in Coconut source)
        return _coconut_tail_call_of((bind))(decode(bytes, r), (lambda text: record(  #65 (line in Coconut source)
            ClusterInfoResponse,  #66 (line in Coconut source)
            [*map(_in_snake_case, ClusterInfoResponse._fields),],  #67 (line in Coconut source)
            _NO_INFO | {  #68 (line in Coconut source)
                name: Bulk(Just(value))  #69 (line in Coconut source)
                for name,  #70 (line in Coconut source)
                _,  #71 (line in Coconut source)
                value in (line.partition(b":") for line in text.splitlines())})))  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterInfoResponseState', 'clusterInfoResponseSlotsAssigned', 'clusterInfoResponseSlotsOK', 'clusterInfoResponseSlotsPfail', 'clusterInfoResponseSlotsFail', 'clusterInfoResponseKnownNodes', 'clusterInfoResponseSize', 'clusterInfoResponseCurrentEpoch', 'clusterInfoResponseMyEpoch', 'clusterInfoResponseStatsMessagesSent', 'clusterInfoResponseStatsMessagesReceived', 'clusterInfoResponseTotalLinksBufferLimitExceeded', 'clusterInfoResponseStatsMessagesPingSent', 'clusterInfoResponseStatsMessagesPingReceived', 'clusterInfoResponseStatsMessagesPongSent', 'clusterInfoResponseStatsMessagesPongReceived', 'clusterInfoResponseStatsMessagesMeetSent', 'clusterInfoResponseStatsMessagesMeetReceived', 'clusterInfoResponseStatsMessagesFailSent', 'clusterInfoResponseStatsMessagesFailReceived', 'clusterInfoResponseStatsMessagesPublishSent', 'clusterInfoResponseStatsMessagesPublishReceived', 'clusterInfoResponseStatsMessagesAuthReqSent', 'clusterInfoResponseStatsMessagesAuthReqReceived', 'clusterInfoResponseStatsMessagesAuthAckSent', 'clusterInfoResponseStatsMessagesAuthAckReceived', 'clusterInfoResponseStatsMessagesUpdateSent', 'clusterInfoResponseStatsMessagesUpdateReceived', 'clusterInfoResponseStatsMessagesMfstartSent', 'clusterInfoResponseStatsMessagesMfstartReceived', 'clusterInfoResponseStatsMessagesModuleSent', 'clusterInfoResponseStatsMessagesModuleReceived', 'clusterInfoResponseStatsMessagesPublishshardSent', 'clusterInfoResponseStatsMessagesPublishshardReceived'))  #65 (line in Coconut source)

def _in_snake_case(field: str) -> str:  #77 (line in Coconut source)
    """What Redis calls a field, such as cluster_slots_ok for clusterInfoResponseSlotsOK."""  #78 (line in Coconut source)
    _coconut_where_name_0 = field.removeprefix("clusterInfoResponse")  #84 (line in Coconut source)


    #: what isn't said
    return (  #79 (line in Coconut source)
        "total_cluster_links_buffer_limit_exceeded"  #80 (line in Coconut source)
        if _coconut_where_name_0 == "TotalLinksBufferLimitExceeded" else  #81 (line in Coconut source)
        "cluster" + re.sub(r"[A-Z]+", lambda m: "_" + m.group().lower(), _coconut_where_name_0))  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_snake_case)  #77 (line in Coconut source)


_NO_INFO: dict[bytes, Reply] = {  #88 (line in Coconut source)
    b"cluster_state": Bulk(Just(b"fail")), **{  #89 (line in Coconut source)
        name.encode(): Integer(0) for name in [  #91 (line in Coconut source)
            "cluster_slots_assigned",  #92 (line in Coconut source)
            "cluster_slots_ok",  #93 (line in Coconut source)
            "cluster_slots_pfail",  #94 (line in Coconut source)
            "cluster_slots_fail",  #95 (line in Coconut source)
            "cluster_known_nodes",  #96 (line in Coconut source)
            "cluster_size",  #97 (line in Coconut source)
            "cluster_current_epoch",  #98 (line in Coconut source)
            "cluster_my_epoch",  #99 (line in Coconut source)
            "cluster_stats_messages_sent",  #100 (line in Coconut source)
            "cluster_stats_messages_received",  #101 (line in Coconut source)
            "total_cluster_links_buffer_limit_exceeded"]}}  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


class _coconut_union_ClusterInfoResponseState(_coconut.union_base):  #108 (line in Coconut source)
    """
    data ClusterInfoResponseState = OK | Down
    """  #111 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[OK], _coconut.typing.Type[Down]], ...]]'  #108 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClusterInfoResponseState]]'  #108 (line in Coconut source)
    else:  #108 (line in Coconut source)
        _coconut_union_variants = ('OK', 'Down')  #108 (line in Coconut source)

    @staticmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterInfoResponseState]:  #117 (line in Coconut source)
        return _coconut_tail_call_of(enumerated)({b"ok": OK(), b"fail": Down()}, r)  #118 (line in Coconut source)


    #: clusterInfo :: RedisCtx m f => m (f ClusterInfoResponse)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #108 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClusterInfoResponseState = _coconut.class_named(_coconut_py_str('ClusterInfoResponseState'))(_coconut_union_ClusterInfoResponseState)  #108 (line in Coconut source)
class OK(_coconut_union_ClusterInfoResponseState, _coconut.collections.namedtuple("OK", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)

class Down(_coconut_union_ClusterInfoResponseState, _coconut.collections.namedtuple("Down", ()), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ()  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    ClusterInfoResponseState: _coconut.typing.TypeAlias = OK | Down  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    _coconut_union_ClusterInfoResponseState.__union_variants__ = (OK, Down)  #108 (line in Coconut source)
    _coconut_union_ClusterInfoResponseState.__union__ = _coconut_union_ClusterInfoResponseState  #108 (line in Coconut source)
    ClusterInfoResponseState = _coconut_union_ClusterInfoResponseState  #108 (line in Coconut source)

clusterInfo: Returning[ClusterInfoResponse] = sendRequest(  #122 (line in Coconut source)
    ClusterInfoResponse, ["CLUSTER", "INFO"])  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


#: clusterMyshardid :: RedisCtx m f => m (f ByteString)
#:  -- returns the shard ID of a node
clusterMyshardid: Returning[bytes] = sendRequest(bytes, ["CLUSTER", "MYSHARDID"])  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


class ClusterNodesResponse(_coconut.NamedTuple("ClusterNodesResponse", [("clusterNodesResponseEntries", '_coconut.typing.Sequence[ClusterNodesResponseEntry]')])):  #132 (line in Coconut source)
    """
    data ClusterNodesResponse = ClusterNodesResponse {..}
    """  #135 (line in Coconut source)

    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('clusterNodesResponseEntries',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        clusterNodesResponseEntries: _coconut.typing.Sequence[ClusterNodesResponseEntry]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterNodesResponseEntries,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)

    @staticmethod  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterNodesResponse]:  #138 (line in Coconut source)
        _coconut_case_match_to_0 = r  #139 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #140 (line in Coconut source)
            text = _coconut.unmatched  #140 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bulk if TYPE_CHECKING or _coconut_type(Bulk) is _coconut_type else _coconut_checkable(Bulk)):  #140 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bulk, 'Bulk', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #140 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #140 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_2[0]  #140 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_0:  #140 (line in Coconut source)
            text = _coconut_match_set_name_text  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                assert _coconut.isinstance(r, Bulk)  #140 (line in Coconut source)
            try:  #141 (line in Coconut source)
                return Right(ClusterNodesResponse([*map(_node, text.splitlines()),]))  #142 (line in Coconut source)
            except (ValueError, IndexError):  #143 (line in Coconut source)
                return _coconut_tail_call_of(Left)(r)  #144 (line in Coconut source)
        else:  #145 (line in Coconut source)
            return _coconut_tail_call_of(Left)(r)  #146 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterNodesResponseEntries',))  #146 (line in Coconut source)

def _node(line: bytes) -> ClusterNodesResponseEntry:  #149 (line in Coconut source)
    """
    A node's line, such as
        07c37df… 127.0.0.1:30004@31004,name slave e7d1eec… 0 1426238317239 4 connected 0-5460
    """  #153 (line in Coconut source)
    [node, address, flags, master, ping, pong, epoch, link, *slots] = line.split()  #154 (line in Coconut source)
    host, _, port = address.split(b"@")[0].split(b",")[0].rpartition(b":")  #155 (line in Coconut source)
    return ClusterNodesResponseEntry(  #156 (line in Coconut source)
        node,  #157 (line in Coconut source)
        host,  #158 (line in Coconut source)
        int(port),  #159 (line in Coconut source)
        flags.split(b","),  #160 (line in Coconut source)
        nothing if master == b"-" else Just(master),  #161 (line in Coconut source)
        int(ping),  #162 (line in Coconut source)
        int(pong),  #163 (line in Coconut source)
        int(epoch),  #164 (line in Coconut source)
        link,  #165 (line in Coconut source)
        [*map(_slot, slots),])  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #149 (line in Coconut source)


def _slot(spec: bytes) -> ClusterNodesResponseSlotSpec:  #170 (line in Coconut source)
    """Such as 1002, 0-5460, [93->-291f8b…] (which is migrating), or [77-<-e7d1ee…]."""  #171 (line in Coconut source)
    slot, arrow, node = spec.strip(b"[]").partition(b"->-")  #172 (line in Coconut source)
    if arrow:  #173 (line in Coconut source)
        return ClusterNodesResponseSlotMigrating(int(slot), node)  #174 (line in Coconut source)
    slot2, arrow2, node2 = spec.strip(b"[]").partition(b"-<-")  #175 (line in Coconut source)
    if arrow2:  #176 (line in Coconut source)
        return ClusterNodesResponseSlotImporting(int(slot2), node2)  #177 (line in Coconut source)
    first, dash, last = spec.partition(b"-")  #178 (line in Coconut source)
    return (  #179 (line in Coconut source)
        ClusterNodesResponseSlotRange(int(first), int(last)) if dash  #180 (line in Coconut source)
        else ClusterNodesResponseSingleSlot(int(first)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slot)  #170 (line in Coconut source)


class ClusterNodesResponseEntry(_coconut.NamedTuple("ClusterNodesResponseEntry", [("clusterNodesResponseNodeId", 'ByteString'), ("clusterNodesResponseNodeIp", 'ByteString'), ("clusterNodesResponseNodePort", 'int'), ("clusterNodesResponseNodeFlags", '_coconut.typing.Sequence[ByteString]'), ("clusterNodesResponseMasterId", 'Maybe[ByteString]'), ("clusterNodesResponsePingSent", 'int'), ("clusterNodesResponsePongReceived", 'int'), ("clusterNodesResponseConfigEpoch", 'int'), ("clusterNodesResponseLinkState", 'ByteString'), ("clusterNodesResponseSlots", '_coconut.typing.Sequence[ClusterNodesResponseSlotSpec]')])):  #185 (line in Coconut source)
    """
    data ClusterNodesResponseEntry = ClusterNodesResponseEntry {..}
    """  #199 (line in Coconut source)


    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('clusterNodesResponseNodeId', 'clusterNodesResponseNodeIp', 'clusterNodesResponseNodePort', 'clusterNodesResponseNodeFlags', 'clusterNodesResponseMasterId', 'clusterNodesResponsePingSent', 'clusterNodesResponsePongReceived', 'clusterNodesResponseConfigEpoch', 'clusterNodesResponseLinkState', 'clusterNodesResponseSlots')  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        clusterNodesResponseNodeId: ByteString  #185 (line in Coconut source)
        clusterNodesResponseNodeIp: ByteString  #185 (line in Coconut source)
        clusterNodesResponseNodePort: int  #185 (line in Coconut source)
        clusterNodesResponseNodeFlags: _coconut.typing.Sequence[ByteString]  #185 (line in Coconut source)
        clusterNodesResponseMasterId: Maybe[ByteString]  #185 (line in Coconut source)
        clusterNodesResponsePingSent: int  #185 (line in Coconut source)
        clusterNodesResponsePongReceived: int  #185 (line in Coconut source)
        clusterNodesResponseConfigEpoch: int  #185 (line in Coconut source)
        clusterNodesResponseLinkState: ByteString  #185 (line in Coconut source)
        clusterNodesResponseSlots: _coconut.typing.Sequence[ClusterNodesResponseSlotSpec]  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterNodesResponseNodeId, clusterNodesResponseNodeIp, clusterNodesResponseNodePort, clusterNodesResponseNodeFlags, clusterNodesResponseMasterId, clusterNodesResponsePingSent, clusterNodesResponsePongReceived, clusterNodesResponseConfigEpoch, clusterNodesResponseLinkState, clusterNodesResponseSlots,) = _coconut.data_field_getters(10)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterNodesResponseNodeId', 'clusterNodesResponseNodeIp', 'clusterNodesResponseNodePort', 'clusterNodesResponseNodeFlags', 'clusterNodesResponseMasterId', 'clusterNodesResponsePingSent', 'clusterNodesResponsePongReceived', 'clusterNodesResponseConfigEpoch', 'clusterNodesResponseLinkState', 'clusterNodesResponseSlots'))  #185 (line in Coconut source)

class _coconut_union_ClusterNodesResponseSlotSpec(_coconut.union_base):  #202 (line in Coconut source)
    """
    data ClusterNodesResponseSlotSpec = ClusterNodesResponseSingleSlot Integer |
        ClusterNodesResponseSlotRange Integer Integer |
        ClusterNodesResponseSlotImporting Integer ByteString |
        ClusterNodesResponseSlotMigrating Integer ByteString
    """  #208 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    if TYPE_CHECKING:  #202 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClusterNodesResponseSingleSlot], _coconut.typing.Type[ClusterNodesResponseSlotRange], _coconut.typing.Type[ClusterNodesResponseSlotImporting], _coconut.typing.Type[ClusterNodesResponseSlotMigrating]], ...]]'  #202 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClusterNodesResponseSlotSpec]]'  #202 (line in Coconut source)
    else:  #202 (line in Coconut source)
        _coconut_union_variants = ('ClusterNodesResponseSingleSlot', 'ClusterNodesResponseSlotRange', 'ClusterNodesResponseSlotImporting', 'ClusterNodesResponseSlotMigrating')  #202 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClusterNodesResponseSlotSpec = _coconut.class_named(_coconut_py_str('ClusterNodesResponseSlotSpec'))(_coconut_union_ClusterNodesResponseSlotSpec)  #202 (line in Coconut source)
class ClusterNodesResponseSingleSlot(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.NamedTuple("ClusterNodesResponseSingleSlot", [("slot", 'int')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('slot',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        slot: int  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slot,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slot',))  #209 (line in Coconut source)
class ClusterNodesResponseSlotRange(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.NamedTuple("ClusterNodesResponseSlotRange", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('start', 'end')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        start: int  #210 (line in Coconut source)
        end: int  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #210 (line in Coconut source)
class ClusterNodesResponseSlotImporting(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.NamedTuple("ClusterNodesResponseSlotImporting", [("slot", 'int'), ("node", 'ByteString')]), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('slot', 'node')  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        slot: int  #211 (line in Coconut source)
        node: ByteString  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slot, node,) = _coconut.data_field_getters(2)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slot', 'node'))  #211 (line in Coconut source)
class ClusterNodesResponseSlotMigrating(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.NamedTuple("ClusterNodesResponseSlotMigrating", [("slot", 'int'), ("node", 'ByteString')]), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('slot', 'node')  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        slot: int  #212 (line in Coconut source)
        node: ByteString  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slot, node,) = _coconut.data_field_getters(2)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slot', 'node'))  #212 (line in Coconut source)


#: clusterNodes :: RedisCtx m f => m (f ClusterNodesResponse)
if TYPE_CHECKING:  #202 (line in Coconut source)
    ClusterNodesResponseSlotSpec: _coconut.typing.TypeAlias = ClusterNodesResponseSingleSlot | ClusterNodesResponseSlotRange | ClusterNodesResponseSlotImporting | ClusterNodesResponseSlotMigrating  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    _coconut_union_ClusterNodesResponseSlotSpec.__union_variants__ = (ClusterNodesResponseSingleSlot, ClusterNodesResponseSlotRange, ClusterNodesResponseSlotImporting, ClusterNodesResponseSlotMigrating)  #202 (line in Coconut source)
    _coconut_union_ClusterNodesResponseSlotSpec.__union__ = _coconut_union_ClusterNodesResponseSlotSpec  #202 (line in Coconut source)
    ClusterNodesResponseSlotSpec = _coconut_union_ClusterNodesResponseSlotSpec  #202 (line in Coconut source)

clusterNodes: Returning[ClusterNodesResponse] = sendRequest(  #216 (line in Coconut source)
    ClusterNodesResponse, ["CLUSTER", "NODES"])  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)


class ClusterSlotsResponse(_coconut.NamedTuple("ClusterSlotsResponse", [("clusterSlotsResponseEntries", '_coconut.typing.Sequence[ClusterSlotsResponseEntry]')])):  #221 (line in Coconut source)
    """
    data ClusterSlotsResponse = ClusterSlotsResponse {..}
    """  #224 (line in Coconut source)

    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('clusterSlotsResponseEntries',)  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        clusterSlotsResponseEntries: _coconut.typing.Sequence[ClusterSlotsResponseEntry]  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotsResponseEntries,) = _coconut.data_field_getters(1)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)

    @staticmethod  #226 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotsResponse]:  #227 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterSlotsResponseEntry]  #228 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ClusterSlotsResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterSlotsResponseEntry]', _coconut_type_expr_0], r))  #228 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotsResponseEntries',))  #227 (line in Coconut source)

class ClusterSlotsResponseEntry(_coconut.NamedTuple("ClusterSlotsResponseEntry", [("clusterSlotsResponseEntryStartSlot", 'int'), ("clusterSlotsResponseEntryEndSlot", 'int'), ("clusterSlotsResponseEntryMaster", 'ClusterSlotsNode'), ("clusterSlotsResponseEntryReplicas", '_coconut.typing.Sequence[ClusterSlotsNode]')])):  #232 (line in Coconut source)
    """
    data ClusterSlotsResponseEntry = ClusterSlotsResponseEntry {..}
    """  #240 (line in Coconut source)

    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('clusterSlotsResponseEntryStartSlot', 'clusterSlotsResponseEntryEndSlot', 'clusterSlotsResponseEntryMaster', 'clusterSlotsResponseEntryReplicas')  #232 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        clusterSlotsResponseEntryStartSlot: int  #232 (line in Coconut source)
        clusterSlotsResponseEntryEndSlot: int  #232 (line in Coconut source)
        clusterSlotsResponseEntryMaster: ClusterSlotsNode  #232 (line in Coconut source)
        clusterSlotsResponseEntryReplicas: _coconut.typing.Sequence[ClusterSlotsNode]  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotsResponseEntryStartSlot, clusterSlotsResponseEntryEndSlot, clusterSlotsResponseEntryMaster, clusterSlotsResponseEntryReplicas,) = _coconut.data_field_getters(4)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)

    @staticmethod  #242 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotsResponseEntry]:  #243 (line in Coconut source)
        _coconut_case_match_to_1 = r  #244 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #245 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #245 (line in Coconut source)
            _coconut_match_set_name_master = _coconut.unmatched  #245 (line in Coconut source)
            _coconut_match_set_name_replicas = _coconut.unmatched  #245 (line in Coconut source)
            start = _coconut.unmatched  #245 (line in Coconut source)
            end = _coconut.unmatched  #245 (line in Coconut source)
            master = _coconut.unmatched  #245 (line in Coconut source)
            replicas = _coconut.unmatched  #245 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk)):  #245 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #245 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #245 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #245 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #245 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_6) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0)):  #245 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.list(_coconut_match_temp_6) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_6) is not _coconut.list else _coconut_match_temp_6  #245 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_7) >= 3:  #245 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut_match_temp_7[0]  #245 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_7[1]  #245 (line in Coconut source)
                                _coconut_match_set_name_master = _coconut_match_temp_7[2]  #245 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_8, Integer if TYPE_CHECKING or _coconut_type(Integer) is _coconut_type else _coconut_checkable(Integer))) and (_coconut.isinstance(_coconut_match_temp_9, Integer if TYPE_CHECKING or _coconut_type(Integer) is _coconut_type else _coconut_checkable(Integer))):  #245 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                                    _coconut_match_temp_12 = _coconut_match_temp_7[3:]  #245 (line in Coconut source)
                                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #245 (line in Coconut source)
                                        _coconut_match_set_name_start = _coconut_match_temp_10[0]  #245 (line in Coconut source)
                                        _coconut_match_set_name_end = _coconut_match_temp_11[0]  #245 (line in Coconut source)
                                        _coconut_match_set_name_replicas = _coconut_match_temp_12  #245 (line in Coconut source)
                                        _coconut_case_match_check_1 = True  #245 (line in Coconut source)
        if _coconut_case_match_check_1:  #245 (line in Coconut source)
            start = _coconut_match_set_name_start  #245 (line in Coconut source)
            end = _coconut_match_set_name_end  #245 (line in Coconut source)
            master = _coconut_match_set_name_master  #245 (line in Coconut source)
            replicas = _coconut_match_set_name_replicas  #245 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types))):  #245 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([Integer(start), Integer(end), master, *replicas]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #245 (line in Coconut source)
            _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterSlotsNode]  #246 (line in Coconut source)
            return _coconut_tail_call_of((bind))(decode(ClusterSlotsNode, master), (lambda node:  #246 (line in Coconut source)
                ((fmap)(_coconut_partial(ClusterSlotsResponseEntry, start, end, node),  #248 (line in Coconut source)
                decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterSlotsNode]', _coconut_type_expr_1], MultiBulk(Just(replicas)))))))  #247 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #250 (line in Coconut source)
            return _coconut_tail_call_of(Left)(r)  #251 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotsResponseEntryStartSlot', 'clusterSlotsResponseEntryEndSlot', 'clusterSlotsResponseEntryMaster', 'clusterSlotsResponseEntryReplicas'))  #251 (line in Coconut source)

class ClusterSlotsNode(_coconut.NamedTuple("ClusterSlotsNode", [("clusterSlotsNodeIP", 'bytes'), ("clusterSlotsNodePort", 'int'), ("clusterSlotsNodeID", 'bytes')])):  #254 (line in Coconut source)
    """
    data ClusterSlotsNode = ClusterSlotsNode {..}
    """  #261 (line in Coconut source)


    #: clusterSlots :: RedisCtx m f => m (f ClusterSlotsResponse)
    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('clusterSlotsNodeIP', 'clusterSlotsNodePort', 'clusterSlotsNodeID')  #254 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        clusterSlotsNodeIP: bytes  #254 (line in Coconut source)
        clusterSlotsNodePort: int  #254 (line in Coconut source)
        clusterSlotsNodeID: bytes  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotsNodeIP, clusterSlotsNodePort, clusterSlotsNodeID,) = _coconut.data_field_getters(3)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotsNodeIP', 'clusterSlotsNodePort', 'clusterSlotsNodeID'))  #254 (line in Coconut source)

clusterSlots: Returning[ClusterSlotsResponse] = sendRequest(  #265 (line in Coconut source)
    ClusterSlotsResponse, ["CLUSTER", "SLOTS"])  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)


class _coconut_union_ClusterSlotStatsMetric(_coconut.union_base):  #270 (line in Coconut source)
    """
    data ClusterSlotStatsMetric = ClusterSlotStatsKeyCount |
        ClusterSlotStatsCpuUsec | ClusterSlotStatsMemoryBytes |
        ClusterSlotStatsNetworkBytesIn | ClusterSlotStatsNetworkBytesOut
    """  #275 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    if TYPE_CHECKING:  #270 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClusterSlotStatsKeyCount], _coconut.typing.Type[ClusterSlotStatsCpuUsec], _coconut.typing.Type[ClusterSlotStatsMemoryBytes], _coconut.typing.Type[ClusterSlotStatsNetworkBytesIn], _coconut.typing.Type[ClusterSlotStatsNetworkBytesOut]], ...]]'  #270 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClusterSlotStatsMetric]]'  #270 (line in Coconut source)
    else:  #270 (line in Coconut source)
        _coconut_union_variants = ('ClusterSlotStatsKeyCount', 'ClusterSlotStatsCpuUsec', 'ClusterSlotStatsMemoryBytes', 'ClusterSlotStatsNetworkBytesIn', 'ClusterSlotStatsNetworkBytesOut')  #270 (line in Coconut source)

    if TYPE_CHECKING:  #283 (line in Coconut source)
        def __encode__(self: ClusterSlotStatsMetric) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #283 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #283 (line in Coconut source)
                if _coconut.isinstance(self, ClusterSlotStatsKeyCount) or _coconut.isinstance(self, ClusterSlotStatsCpuUsec) or _coconut.isinstance(self, ClusterSlotStatsMemoryBytes) or _coconut.isinstance(self, ClusterSlotStatsNetworkBytesIn) or _coconut.isinstance(self, ClusterSlotStatsNetworkBytesOut):  #283 (line in Coconut source)
                    pass  #283 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #283 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsKeyCount):  #285 (line in Coconut source)
                return b"KEY-COUNT"  #285 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsCpuUsec):  #286 (line in Coconut source)
                return b"CPU-USEC"  #286 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsMemoryBytes):  #287 (line in Coconut source)
                return b"MEMORY-BYTES"  #287 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsNetworkBytesIn):  #288 (line in Coconut source)
                return b"NETWORK-BYTES-IN"  #288 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsNetworkBytesOut):  #289 (line in Coconut source)
                return b"NETWORK-BYTES-OUT"  #289 (line in Coconut source)


            raise _coconut.NotImplementedError  #283 (line in Coconut source)
    else:  #283 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #283 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #283 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #283 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #283 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
            if not _coconut_match_check_0:  #285 (line in Coconut source)
                if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, ClusterSlotStatsKeyCount):  #285 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is ClusterSlotStatsKeyCount and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, ClusterSlotStatsKeyCount, 'ClusterSlotStatsKeyCount', 0)  #285 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #285 (line in Coconut source)
                            if not _coconut_match_kwargs:  #285 (line in Coconut source)
                                _coconut_match_check_0 = True  #285 (line in Coconut source)
                if _coconut_match_check_0:  #285 (line in Coconut source)

                    return b"KEY-COUNT"  #285 (line in Coconut source)

            if not _coconut_match_check_0:  #286 (line in Coconut source)
                if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #286 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, ClusterSlotStatsCpuUsec):  #286 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is ClusterSlotStatsCpuUsec and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, ClusterSlotStatsCpuUsec, 'ClusterSlotStatsCpuUsec', 0)  #286 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #286 (line in Coconut source)
                            if not _coconut_match_kwargs:  #286 (line in Coconut source)
                                _coconut_match_check_0 = True  #286 (line in Coconut source)
                if _coconut_match_check_0:  #286 (line in Coconut source)

                    return b"CPU-USEC"  #286 (line in Coconut source)

            if not _coconut_match_check_0:  #287 (line in Coconut source)
                if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #287 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, ClusterSlotStatsMemoryBytes):  #287 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is ClusterSlotStatsMemoryBytes and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, ClusterSlotStatsMemoryBytes, 'ClusterSlotStatsMemoryBytes', 0)  #287 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #287 (line in Coconut source)
                            if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                _coconut_match_check_0 = True  #287 (line in Coconut source)
                if _coconut_match_check_0:  #287 (line in Coconut source)

                    return b"MEMORY-BYTES"  #287 (line in Coconut source)

            if not _coconut_match_check_0:  #288 (line in Coconut source)
                if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #288 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, ClusterSlotStatsNetworkBytesIn):  #288 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is ClusterSlotStatsNetworkBytesIn and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, ClusterSlotStatsNetworkBytesIn, 'ClusterSlotStatsNetworkBytesIn', 0)  #288 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #288 (line in Coconut source)
                            if not _coconut_match_kwargs:  #288 (line in Coconut source)
                                _coconut_match_check_0 = True  #288 (line in Coconut source)
                if _coconut_match_check_0:  #288 (line in Coconut source)

                    return b"NETWORK-BYTES-IN"  #288 (line in Coconut source)

            if not _coconut_match_check_0:  #289 (line in Coconut source)
                if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #289 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, ClusterSlotStatsNetworkBytesOut):  #289 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is ClusterSlotStatsNetworkBytesOut and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, ClusterSlotStatsNetworkBytesOut, 'ClusterSlotStatsNetworkBytesOut', 0)  #289 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #289 (line in Coconut source)
                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                _coconut_match_check_0 = True  #289 (line in Coconut source)
                if _coconut_match_check_0:  #289 (line in Coconut source)

                    return b"NETWORK-BYTES-OUT"  #289 (line in Coconut source)



            if _coconut_match_check_0 is False:  #283 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #270 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClusterSlotStatsMetric = _coconut.class_named(_coconut_py_str('ClusterSlotStatsMetric'))(_coconut_union_ClusterSlotStatsMetric)  #270 (line in Coconut source)
class ClusterSlotStatsKeyCount(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsKeyCount", ()), _coconut.union_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ()  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)

class ClusterSlotStatsCpuUsec(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsCpuUsec", ()), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ()  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)

class ClusterSlotStatsMemoryBytes(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsMemoryBytes", ()), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ()  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)

class ClusterSlotStatsNetworkBytesIn(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsNetworkBytesIn", ()), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ()  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)

class ClusterSlotStatsNetworkBytesOut(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsNetworkBytesOut", ()), _coconut.union_variant):  #280 (line in Coconut source)
    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ()  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    ClusterSlotStatsMetric: _coconut.typing.TypeAlias = ClusterSlotStatsKeyCount | ClusterSlotStatsCpuUsec | ClusterSlotStatsMemoryBytes | ClusterSlotStatsNetworkBytesIn | ClusterSlotStatsNetworkBytesOut  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    _coconut_union_ClusterSlotStatsMetric.__union_variants__ = (ClusterSlotStatsKeyCount, ClusterSlotStatsCpuUsec, ClusterSlotStatsMemoryBytes, ClusterSlotStatsNetworkBytesIn, ClusterSlotStatsNetworkBytesOut)  #270 (line in Coconut source)
    _coconut_union_ClusterSlotStatsMetric.__union__ = _coconut_union_ClusterSlotStatsMetric  #270 (line in Coconut source)
    ClusterSlotStatsMetric = _coconut_union_ClusterSlotStatsMetric  #270 (line in Coconut source)

class ClusterSlotStatsOrderByOpts(_coconut.NamedTuple("ClusterSlotStatsOrderByOpts", [("clusterSlotStatsOrderByLimit", 'Maybe[int]'), ("clusterSlotStatsOrderByDirection", 'SortOrder')])):  #292 (line in Coconut source)
    """
    data ClusterSlotStatsOrderByOpts = ClusterSlotStatsOrderByOpts {..}
    """  #298 (line in Coconut source)


    #: defaultClusterSlotStatsOrderByOpts :: ClusterSlotStatsOrderByOpts
    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('clusterSlotStatsOrderByLimit', 'clusterSlotStatsOrderByDirection')  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        clusterSlotStatsOrderByLimit: Maybe[int]  #292 (line in Coconut source)
        clusterSlotStatsOrderByDirection: SortOrder  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotStatsOrderByLimit, clusterSlotStatsOrderByDirection,) = _coconut.data_field_getters(2)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    def __new__(cls,  #292 (line in Coconut source)
        clusterSlotStatsOrderByLimit: Maybe[int]=nothing,  #293 (line in Coconut source)
        clusterSlotStatsOrderByDirection: SortOrder=Desc()):  #294 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (clusterSlotStatsOrderByLimit, clusterSlotStatsOrderByDirection))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #292 (line in Coconut source)
        _field_defaults = {"clusterSlotStatsOrderByLimit": __new__.__defaults__[0], "clusterSlotStatsOrderByDirection": __new__.__defaults__[1]}  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotStatsOrderByLimit', 'clusterSlotStatsOrderByDirection'))  #292 (line in Coconut source)

defaultClusterSlotStatsOrderByOpts: ClusterSlotStatsOrderByOpts = (  #302 (line in Coconut source)
    ClusterSlotStatsOrderByOpts())  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #302 (line in Coconut source)
    _coconut.globals())  #303 (line in Coconut source)


class _coconut_union_ClusterSlotStatsQuery(_coconut.union_base):  #307 (line in Coconut source)
    """
    data ClusterSlotStatsQuery = ClusterSlotStatsSlotsRange Integer Integer |
        ClusterSlotStatsOrderBy ClusterSlotStatsMetric ClusterSlotStatsOrderByOpts
    """  #311 (line in Coconut source)
    __slots__ = ()  #307 (line in Coconut source)
    if TYPE_CHECKING:  #307 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClusterSlotStatsSlotsRange], _coconut.typing.Type[ClusterSlotStatsOrderBy]], ...]]'  #307 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClusterSlotStatsQuery]]'  #307 (line in Coconut source)
    else:  #307 (line in Coconut source)
        _coconut_union_variants = ('ClusterSlotStatsSlotsRange', 'ClusterSlotStatsOrderBy')  #307 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClusterSlotStatsQuery = _coconut.class_named(_coconut_py_str('ClusterSlotStatsQuery'))(_coconut_union_ClusterSlotStatsQuery)  #307 (line in Coconut source)
class ClusterSlotStatsSlotsRange(_coconut_union_ClusterSlotStatsQuery, _coconut.NamedTuple("ClusterSlotStatsSlotsRange", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #312 (line in Coconut source)
    __slots__ = ()  #312 (line in Coconut source)
    _coconut_is_data = True  #312 (line in Coconut source)
    __match_args__ = ('start', 'end')  #312 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #312 (line in Coconut source)
    def __eq__(self, other):  #312 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #312 (line in Coconut source)
    def __hash__(self):  #312 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #312 (line in Coconut source)
    if not TYPE_CHECKING:  #312 (line in Coconut source)
        start: int  #312 (line in Coconut source)
        end: int  #312 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #312 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #312 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #312 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #312 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #312 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #312 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #312 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #312 (line in Coconut source)

class ClusterSlotStatsOrderBy(_coconut_union_ClusterSlotStatsQuery, _coconut.NamedTuple("ClusterSlotStatsOrderBy", [("metric", 'ClusterSlotStatsMetric'), ("opts", 'ClusterSlotStatsOrderByOpts')]), _coconut.union_variant):  #314 (line in Coconut source)
    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('metric', 'opts')  #314 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        metric: ClusterSlotStatsMetric  #314 (line in Coconut source)
        opts: ClusterSlotStatsOrderByOpts  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (metric, opts,) = _coconut.data_field_getters(2)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('metric', 'opts'))  #314 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    ClusterSlotStatsQuery: _coconut.typing.TypeAlias = ClusterSlotStatsSlotsRange | ClusterSlotStatsOrderBy  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    _coconut_union_ClusterSlotStatsQuery.__union_variants__ = (ClusterSlotStatsSlotsRange, ClusterSlotStatsOrderBy)  #307 (line in Coconut source)
    _coconut_union_ClusterSlotStatsQuery.__union__ = _coconut_union_ClusterSlotStatsQuery  #307 (line in Coconut source)
    ClusterSlotStatsQuery = _coconut_union_ClusterSlotStatsQuery  #307 (line in Coconut source)

class ClusterSlotStatsResponse(_coconut.NamedTuple("ClusterSlotStatsResponse", [("clusterSlotStatsResponseEntries", '_coconut.typing.Sequence[ClusterSlotStatsResponseEntry]')])):  #320 (line in Coconut source)
    """
    data ClusterSlotStatsResponse = ClusterSlotStatsResponse {..}
    """  #325 (line in Coconut source)

    __slots__ = ()  #320 (line in Coconut source)
    _coconut_is_data = True  #320 (line in Coconut source)
    __match_args__ = ('clusterSlotStatsResponseEntries',)  #320 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #320 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #320 (line in Coconut source)
    def __eq__(self, other):  #320 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #320 (line in Coconut source)
    def __hash__(self):  #320 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #320 (line in Coconut source)
    if not TYPE_CHECKING:  #320 (line in Coconut source)
        clusterSlotStatsResponseEntries: _coconut.typing.Sequence[ClusterSlotStatsResponseEntry]  #320 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #320 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #320 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #320 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #320 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #320 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotStatsResponseEntries,) = _coconut.data_field_getters(1)  #320 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #320 (line in Coconut source)

    @staticmethod  #327 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotStatsResponse]:  #328 (line in Coconut source)
        _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterSlotStatsResponseEntry]  #329 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ClusterSlotStatsResponse,  #330 (line in Coconut source)
            decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterSlotStatsResponseEntry]', _coconut_type_expr_2], r))  #329 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotStatsResponseEntries',))  #328 (line in Coconut source)

class ClusterSlotStatsResponseEntry(_coconut.NamedTuple("ClusterSlotStatsResponseEntry", [("clusterSlotStatsResponseEntrySlot", 'int'), ("clusterSlotStatsResponseEntryKeyCount", 'Maybe[int]'), ("clusterSlotStatsResponseEntryCpuUsec", 'Maybe[int]'), ("clusterSlotStatsResponseEntryMemoryBytes", 'Maybe[int]'), ("clusterSlotStatsResponseEntryNetworkBytesIn", 'Maybe[int]'), ("clusterSlotStatsResponseEntryNetworkBytesOut", 'Maybe[int]')])):  #334 (line in Coconut source)
    """
    data ClusterSlotStatsResponseEntry = ClusterSlotStatsResponseEntry {..}
    """  #344 (line in Coconut source)

    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ('clusterSlotStatsResponseEntrySlot', 'clusterSlotStatsResponseEntryKeyCount', 'clusterSlotStatsResponseEntryCpuUsec', 'clusterSlotStatsResponseEntryMemoryBytes', 'clusterSlotStatsResponseEntryNetworkBytesIn', 'clusterSlotStatsResponseEntryNetworkBytesOut')  #334 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        clusterSlotStatsResponseEntrySlot: int  #334 (line in Coconut source)
        clusterSlotStatsResponseEntryKeyCount: Maybe[int]  #334 (line in Coconut source)
        clusterSlotStatsResponseEntryCpuUsec: Maybe[int]  #334 (line in Coconut source)
        clusterSlotStatsResponseEntryMemoryBytes: Maybe[int]  #334 (line in Coconut source)
        clusterSlotStatsResponseEntryNetworkBytesIn: Maybe[int]  #334 (line in Coconut source)
        clusterSlotStatsResponseEntryNetworkBytesOut: Maybe[int]  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotStatsResponseEntrySlot, clusterSlotStatsResponseEntryKeyCount, clusterSlotStatsResponseEntryCpuUsec, clusterSlotStatsResponseEntryMemoryBytes, clusterSlotStatsResponseEntryNetworkBytesIn, clusterSlotStatsResponseEntryNetworkBytesOut,) = _coconut.data_field_getters(6)  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)

    @staticmethod  #346 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotStatsResponseEntry]:  #347 (line in Coconut source)
        _coconut_case_match_to_2 = r  #348 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #349 (line in Coconut source)
        if TYPE_CHECKING:  #349 (line in Coconut source)
            _coconut_match_set_name_slot = _coconut.unmatched  #349 (line in Coconut source)
            _coconut_match_set_name_metrics = _coconut.unmatched  #349 (line in Coconut source)
            slot = _coconut.unmatched  #349 (line in Coconut source)
            metrics = _coconut.unmatched  #349 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk)):  #349 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_2, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #349 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #349 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #349 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #349 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 2):  #349 (line in Coconut source)
                            _coconut_match_set_name_slot = _coconut_match_temp_26[0]  #349 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #349 (line in Coconut source)
                            _coconut_match_set_name_metrics = _coconut_match_temp_26[1]  #349 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_27, Integer if TYPE_CHECKING or _coconut_type(Integer) is _coconut_type else _coconut_checkable(Integer)):  #349 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                                if _coconut_match_temp_28 is not None:  #349 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #349 (line in Coconut source)
        if _coconut_case_match_check_2:  #349 (line in Coconut source)
            slot = _coconut_match_set_name_slot  #349 (line in Coconut source)
            metrics = _coconut_match_set_name_metrics  #349 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #349 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([Integer(_) as slot, metrics]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #349 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #349 (line in Coconut source)
            if TYPE_CHECKING:  #349 (line in Coconut source)
                assert _coconut.isinstance(slot, Integer)  #349 (line in Coconut source)
            return _coconut_tail_call_of((bind))(namedReplies(metrics),  #350 (line in Coconut source)
                (lambda found: record(  #351 (line in Coconut source)
                    ClusterSlotStatsResponseEntry, _METRICS, found | {b"slot": slot})))  #352 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #355 (line in Coconut source)
            return _coconut_tail_call_of(record)(ClusterSlotStatsResponseEntry, _METRICS, r)  #356 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotStatsResponseEntrySlot', 'clusterSlotStatsResponseEntryKeyCount', 'clusterSlotStatsResponseEntryCpuUsec', 'clusterSlotStatsResponseEntryMemoryBytes', 'clusterSlotStatsResponseEntryNetworkBytesIn', 'clusterSlotStatsResponseEntryNetworkBytesOut'))  #356 (line in Coconut source)

_METRICS = (  #359 (line in Coconut source)
    "slot",  #360 (line in Coconut source)
    "key-count",  #361 (line in Coconut source)
    "cpu-usec",  #362 (line in Coconut source)
    "memory-bytes",  #363 (line in Coconut source)
    "network-bytes-in",  #364 (line in Coconut source)
    "network-bytes-out")  #365 (line in Coconut source)


if TYPE_CHECKING:  #369 (line in Coconut source)
    def _clusterSlotStatsQueryArgs(query: ClusterSlotStatsQuery) -> T.List[T.Any]:  #369 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #369 (line in Coconut source)
            if _coconut.isinstance(query, ClusterSlotStatsSlotsRange) or _coconut.isinstance(query, ClusterSlotStatsOrderBy):  #369 (line in Coconut source)
                pass  #369 (line in Coconut source)
            else:  #369 (line in Coconut source)
                _coconut.match_must_be_total(query)  #369 (line in Coconut source)
        if _coconut.isinstance(query, ClusterSlotStatsSlotsRange):  #371 (line in Coconut source)
            start = query.start  #371 (line in Coconut source)
            end = query.end  #371 (line in Coconut source)
            return ["SLOTSRANGE", start, end]  #371 (line in Coconut source)
        if _coconut.isinstance(query, ClusterSlotStatsOrderBy):  #372 (line in Coconut source)
            metric = query.metric  #372 (line in Coconut source)
            opts = query.opts  #373 (line in Coconut source)
            return ["ORDERBY",  #373 (line in Coconut source)
                metric,  #374 (line in Coconut source)
                *option(opts.clusterSlotStatsOrderByLimit, "LIMIT"),  #375 (line in Coconut source)
                opts.clusterSlotStatsOrderByDirection]  #376 (line in Coconut source)


        raise _coconut.NotImplementedError  #369 (line in Coconut source)
else:  #369 (line in Coconut source)
    @_coconut_match_params('1 query', {"query": 'ClusterSlotStatsQuery', "return": 'T.List[T.Any]'})  #369 (line in Coconut source)
    def _clusterSlotStatsQueryArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #369 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
        if not _coconut_match_check_1:  #371 (line in Coconut source)
            if _coconut_match_args_len == 1:  #371 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #371 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, ClusterSlotStatsSlotsRange):  #371 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is ClusterSlotStatsSlotsRange and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, ClusterSlotStatsSlotsRange, 'ClusterSlotStatsSlotsRange', 2)  #371 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #371 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_30[0]  #371 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_30[1]  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_1 = True  #371 (line in Coconut source)
            if _coconut_match_check_1:  #371 (line in Coconut source)
                start = _coconut_match_set_name_start  #371 (line in Coconut source)
                end = _coconut_match_set_name_end  #371 (line in Coconut source)

                return ["SLOTSRANGE", start, end]  #371 (line in Coconut source)

        if not _coconut_match_check_1:  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, ClusterSlotStatsOrderBy):  #372 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is ClusterSlotStatsOrderBy and _coconut.len(_coconut_match_temp_31) == 2 else _coconut_match_data_fields(_coconut_match_temp_31, ClusterSlotStatsOrderBy, 'ClusterSlotStatsOrderBy', 2)  #372 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_metric = _coconut_match_temp_32[0]  #372 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_32[1]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_1 = True  #372 (line in Coconut source)
            if _coconut_match_check_1:  #372 (line in Coconut source)
                metric = _coconut_match_set_name_metric  #372 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #372 (line in Coconut source)

                return ["ORDERBY",  #373 (line in Coconut source)
                    metric,  #374 (line in Coconut source)
                    *option(opts.clusterSlotStatsOrderByLimit, "LIMIT"),  #375 (line in Coconut source)
                    opts.clusterSlotStatsOrderByDirection]  #376 (line in Coconut source)



        if _coconut_match_check_1 is False:  #369 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clusterSlotStatsQueryArgs', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)




@_coconut_tco  #380 (line in Coconut source)
def clusterSlotStats(  #380 (line in Coconut source)
    query: ClusterSlotStatsQuery  #381 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #382 (line in Coconut source)
    """
    clusterSlotStats :: RedisCtx m f => ClusterSlotStatsQuery -> m (f ClusterSlotStatsResponse)
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #386 (line in Coconut source)
        ClusterSlotStatsResponse,  #387 (line in Coconut source)
        ["CLUSTER", "SLOT-STATS", *_clusterSlotStatsQueryArgs(query)])  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStats)  #380 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def clusterSlotStatsSlotsRange(  #392 (line in Coconut source)
    startSlot: int,  #393 (line in Coconut source)
    endSlot: int  #394 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #395 (line in Coconut source)
    """
    clusterSlotStatsSlotsRange :: RedisCtx m f => Integer -> Integer -> m (f ClusterSlotStatsResponse)
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(clusterSlotStats)(ClusterSlotStatsSlotsRange(startSlot, endSlot))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStatsSlotsRange)  #392 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def clusterSlotStatsOrderBy(  #402 (line in Coconut source)
    metric: ClusterSlotStatsMetric  #403 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #404 (line in Coconut source)
    """
    clusterSlotStatsOrderBy :: RedisCtx m f => ClusterSlotStatsMetric -> m (f ClusterSlotStatsResponse)
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(clusterSlotStatsOrderByOpts)(metric, defaultClusterSlotStatsOrderByOpts)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStatsOrderBy)  #402 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def clusterSlotStatsOrderByOpts(  #411 (line in Coconut source)
    metric: ClusterSlotStatsMetric,  #412 (line in Coconut source)
    opts: ClusterSlotStatsOrderByOpts  #413 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #414 (line in Coconut source)
    """
    clusterSlotStatsOrderByOpts :: RedisCtx m f => ClusterSlotStatsMetric ->
        ClusterSlotStatsOrderByOpts -> m (f ClusterSlotStatsResponse)
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(clusterSlotStats)(ClusterSlotStatsOrderBy(metric, opts))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStatsOrderByOpts)  #411 (line in Coconut source)


class ClusterMigrationSlotRange(_coconut.NamedTuple("ClusterMigrationSlotRange", [("clusterMigrationSlotRangeStart", 'int'), ("clusterMigrationSlotRangeEnd", 'int')])):  #422 (line in Coconut source)
    """
    data ClusterMigrationSlotRange = ClusterMigrationSlotRange {..}
    """  #428 (line in Coconut source)


    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ('clusterMigrationSlotRangeStart', 'clusterMigrationSlotRangeEnd')  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        clusterMigrationSlotRangeStart: int  #422 (line in Coconut source)
        clusterMigrationSlotRangeEnd: int  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterMigrationSlotRangeStart, clusterMigrationSlotRangeEnd,) = _coconut.data_field_getters(2)  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterMigrationSlotRangeStart', 'clusterMigrationSlotRangeEnd'))  #422 (line in Coconut source)

class ClusterMigrationTask(_coconut.NamedTuple("ClusterMigrationTask", [("clusterMigrationTaskId", 'bytes'), ("clusterMigrationTaskSlots", '_coconut.typing.Sequence[ClusterMigrationSlotRange]'), ("clusterMigrationTaskSource", 'Maybe[bytes]'), ("clusterMigrationTaskDest", 'Maybe[bytes]'), ("clusterMigrationTaskOperation", 'Maybe[bytes]'), ("clusterMigrationTaskState", 'Maybe[bytes]'), ("clusterMigrationTaskLastError", 'Maybe[bytes]'), ("clusterMigrationTaskRetries", 'Maybe[int]'), ("clusterMigrationTaskCreateTime", 'Maybe[int]'), ("clusterMigrationTaskStartTime", 'Maybe[int]'), ("clusterMigrationTaskEndTime", 'Maybe[int]'), ("clusterMigrationTaskWritePauseMs", 'Maybe[int]')])):  #431 (line in Coconut source)
    """
    data ClusterMigrationTask = ClusterMigrationTask {..}
    """  #447 (line in Coconut source)

    __slots__ = ()  #431 (line in Coconut source)
    _coconut_is_data = True  #431 (line in Coconut source)
    __match_args__ = ('clusterMigrationTaskId', 'clusterMigrationTaskSlots', 'clusterMigrationTaskSource', 'clusterMigrationTaskDest', 'clusterMigrationTaskOperation', 'clusterMigrationTaskState', 'clusterMigrationTaskLastError', 'clusterMigrationTaskRetries', 'clusterMigrationTaskCreateTime', 'clusterMigrationTaskStartTime', 'clusterMigrationTaskEndTime', 'clusterMigrationTaskWritePauseMs')  #431 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #431 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #431 (line in Coconut source)
    def __eq__(self, other):  #431 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #431 (line in Coconut source)
    def __hash__(self):  #431 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #431 (line in Coconut source)
    if not TYPE_CHECKING:  #431 (line in Coconut source)
        clusterMigrationTaskId: bytes  #431 (line in Coconut source)
        clusterMigrationTaskSlots: _coconut.typing.Sequence[ClusterMigrationSlotRange]  #431 (line in Coconut source)
        clusterMigrationTaskSource: Maybe[bytes]  #431 (line in Coconut source)
        clusterMigrationTaskDest: Maybe[bytes]  #431 (line in Coconut source)
        clusterMigrationTaskOperation: Maybe[bytes]  #431 (line in Coconut source)
        clusterMigrationTaskState: Maybe[bytes]  #431 (line in Coconut source)
        clusterMigrationTaskLastError: Maybe[bytes]  #431 (line in Coconut source)
        clusterMigrationTaskRetries: Maybe[int]  #431 (line in Coconut source)
        clusterMigrationTaskCreateTime: Maybe[int]  #431 (line in Coconut source)
        clusterMigrationTaskStartTime: Maybe[int]  #431 (line in Coconut source)
        clusterMigrationTaskEndTime: Maybe[int]  #431 (line in Coconut source)
        clusterMigrationTaskWritePauseMs: Maybe[int]  #431 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #431 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #431 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #431 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #431 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #431 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterMigrationTaskId, clusterMigrationTaskSlots, clusterMigrationTaskSource, clusterMigrationTaskDest, clusterMigrationTaskOperation, clusterMigrationTaskState, clusterMigrationTaskLastError, clusterMigrationTaskRetries, clusterMigrationTaskCreateTime, clusterMigrationTaskStartTime, clusterMigrationTaskEndTime, clusterMigrationTaskWritePauseMs,) = _coconut.data_field_getters(12)  #431 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #431 (line in Coconut source)

    @staticmethod  #449 (line in Coconut source)
    @_coconut_tco  #450 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterMigrationTask]:  #450 (line in Coconut source)
        # (what's empty isn't known)
        _coconut_case_match_to_3 = r  #452 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #453 (line in Coconut source)
        if TYPE_CHECKING:  #453 (line in Coconut source)
            _coconut_match_set_name_nested = _coconut.unmatched  #453 (line in Coconut source)
            nested = _coconut.unmatched  #453 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk)):  #453 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_3, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #453 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #453 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_temp_33[0]  #453 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #453 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut_matched_fields  #453 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #453 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35[0]  #453 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 1):  #453 (line in Coconut source)
                            _coconut_match_set_name_nested = _coconut_match_temp_36[0]  #453 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_36[0]  #453 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_37, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk)):  #453 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #453 (line in Coconut source)
                                if _coconut_match_temp_38 is not None:  #453 (line in Coconut source)
                                    _coconut_case_match_check_3 = True  #453 (line in Coconut source)
        if _coconut_case_match_check_3:  #453 (line in Coconut source)
            nested = _coconut_match_set_name_nested  #453 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #453 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([MultiBulk(_) as nested]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #453 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #453 (line in Coconut source)
            if TYPE_CHECKING:  #453 (line in Coconut source)
                assert _coconut.isinstance(nested, MultiBulk)  #453 (line in Coconut source)
            return _coconut_tail_call_of(decode)(ClusterMigrationTask, nested)  #454 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #455 (line in Coconut source)
            return _coconut_tail_call_of((bind))(namedReplies(r), (lambda found: record(  #456 (line in Coconut source)
                ClusterMigrationTask,  #457 (line in Coconut source)
                _MIGRATION,  #458 (line in Coconut source)
                {b"slots": MultiBulk(Just([]))} | {  #459 (line in Coconut source)
                    name: value  #460 (line in Coconut source)
                    for name, value in found.items()  #461 (line in Coconut source)
                    if value != Bulk(Just(b""))})))  #462 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterMigrationTaskId', 'clusterMigrationTaskSlots', 'clusterMigrationTaskSource', 'clusterMigrationTaskDest', 'clusterMigrationTaskOperation', 'clusterMigrationTaskState', 'clusterMigrationTaskLastError', 'clusterMigrationTaskRetries', 'clusterMigrationTaskCreateTime', 'clusterMigrationTaskStartTime', 'clusterMigrationTaskEndTime', 'clusterMigrationTaskWritePauseMs'))  #456 (line in Coconut source)

_MIGRATION = (  #467 (line in Coconut source)
    "id",  #468 (line in Coconut source)
    "slots",  #469 (line in Coconut source)
    "source",  #470 (line in Coconut source)
    "dest",  #471 (line in Coconut source)
    "operation",  #472 (line in Coconut source)
    "state",  #473 (line in Coconut source)
    "last_error",  #474 (line in Coconut source)
    "retries",  #475 (line in Coconut source)
    "create_time",  #476 (line in Coconut source)
    "start_time",  #477 (line in Coconut source)
    "end_time",  #478 (line in Coconut source)
    "write_pause_ms")  #479 (line in Coconut source)


class ClusterMigrationStatusResponse(_coconut.NamedTuple("ClusterMigrationStatusResponse", [("clusterMigrationStatusTasks", '_coconut.typing.Sequence[ClusterMigrationTask]')])):  #483 (line in Coconut source)
    """
    data ClusterMigrationStatusResponse = ClusterMigrationStatusResponse {..}
    """  #486 (line in Coconut source)

    __slots__ = ()  #483 (line in Coconut source)
    _coconut_is_data = True  #483 (line in Coconut source)
    __match_args__ = ('clusterMigrationStatusTasks',)  #483 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #483 (line in Coconut source)
    def __eq__(self, other):  #483 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #483 (line in Coconut source)
    def __hash__(self):  #483 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #483 (line in Coconut source)
    if not TYPE_CHECKING:  #483 (line in Coconut source)
        clusterMigrationStatusTasks: _coconut.typing.Sequence[ClusterMigrationTask]  #483 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #483 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #483 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #483 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #483 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #483 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterMigrationStatusTasks,) = _coconut.data_field_getters(1)  #483 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #483 (line in Coconut source)

    @staticmethod  #488 (line in Coconut source)
    @_coconut_tco  #489 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterMigrationStatusResponse]:  #489 (line in Coconut source)
        _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterMigrationTask]  #490 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ClusterMigrationStatusResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterMigrationTask]', _coconut_type_expr_3], r))  #490 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterMigrationStatusTasks',))  #489 (line in Coconut source)

@_coconut_tco  #494 (line in Coconut source)
def clusterMigrationImport(slotRanges: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]) -> Returning[bytes]:  #494 (line in Coconut source)
    """
    clusterMigrationImport :: RedisCtx m f => NonEmpty (Integer, Integer) -> m (f ByteString)
    -- starts an atomic slot migration import task on the current node
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["CLUSTER", "MIGRATION", "IMPORT", *flatten(slotRanges)])  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterMigrationImport)  #494 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def clusterMigrationCancelId(taskId: ByteString) -> Returning[int]:  #502 (line in Coconut source)
    """
    clusterMigrationCancelId :: RedisCtx m f => ByteString -> m (f Integer)
    -- cancels an ongoing migration task by task ID
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["CLUSTER", "MIGRATION", "CANCEL", "ID", taskId])  #507 (line in Coconut source)


#: clusterMigrationCancelAll :: RedisCtx m f => m (f Integer)
#:  -- cancels all ongoing migration tasks
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterMigrationCancelId)  #502 (line in Coconut source)


clusterMigrationCancelAll: Returning[int] = sendRequest(  #512 (line in Coconut source)
    int, ["CLUSTER", "MIGRATION", "CANCEL", "ALL"])  #513 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #512 (line in Coconut source)


#: clusterMigrationStatus :: RedisCtx m f => m (f ClusterMigrationStatusResponse)
#:  -- returns the status of current and completed atomic slot migration tasks
clusterMigrationStatus: Returning[ClusterMigrationStatusResponse] = sendRequest(  #519 (line in Coconut source)
    ClusterMigrationStatusResponse, ["CLUSTER", "MIGRATION", "STATUS"])  #520 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #519 (line in Coconut source)


#: clusterMigrationStatusAll :: RedisCtx m f => m (f ClusterMigrationStatusResponse)
#:  -- returns the status of all current and completed atomic slot migration tasks
clusterMigrationStatusAll: Returning[ClusterMigrationStatusResponse] = sendRequest(  #526 (line in Coconut source)
    ClusterMigrationStatusResponse, ["CLUSTER", "MIGRATION", "STATUS", "ALL"])  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #526 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def clusterMigrationStatusId(  #531 (line in Coconut source)
    taskId: ByteString  #532 (line in Coconut source)
    ) -> Returning[ClusterMigrationStatusResponse]:  #533 (line in Coconut source)
    """
    clusterMigrationStatusId :: RedisCtx m f => ByteString -> m (f ClusterMigrationStatusResponse)
    -- returns the status of a specific atomic slot migration task
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #538 (line in Coconut source)
        ClusterMigrationStatusResponse, ["CLUSTER", "MIGRATION", "STATUS", "ID", taskId])  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterMigrationStatusId)  #531 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def clusterSetSlotNode(slot: int, node: ByteString) -> Returning[Status]:  #543 (line in Coconut source)
    """
    clusterSetSlotNode :: RedisCtx m f => Integer -> ByteString -> m (f Status)
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "NODE", node])  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotNode)  #543 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def clusterSetSlotStable(slot: int) -> Returning[Status]:  #550 (line in Coconut source)
    """
    clusterSetSlotStable :: RedisCtx m f => Integer -> m (f Status)
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "STABLE"])  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotStable)  #550 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def clusterSetSlotImporting(slot: int, sourceNodeId: ByteString) -> Returning[Status]:  #557 (line in Coconut source)
    """
    clusterSetSlotImporting :: RedisCtx m f => Integer -> ByteString -> m (f Status)
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "IMPORTING", sourceNodeId])  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotImporting)  #557 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def clusterSetSlotMigrating(  #564 (line in Coconut source)
    slot: int,  #565 (line in Coconut source)
    destinationNodeId: ByteString  #566 (line in Coconut source)
    ) -> Returning[Status]:  #567 (line in Coconut source)
    """
    clusterSetSlotMigrating :: RedisCtx m f => Integer -> ByteString -> m (f Status)
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "MIGRATING", destinationNodeId])  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotMigrating)  #564 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def clusterGetKeysInSlot(slot: int, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #574 (line in Coconut source)
    """
    clusterGetKeysInSlot :: RedisCtx m f => Integer -> Integer -> m (f [ByteString])
    """  #577 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #578 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_4], ["CLUSTER", "GETKEYSINSLOT", slot, count])  #578 (line in Coconut source)


#: command :: RedisCtx m f => m (f [CMD.CommandInfo])
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterGetKeysInSlot)  #574 (line in Coconut source)


_coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[CommandInfo]  #582 (line in Coconut source)
command: Returning[_coconut.typing.Sequence[CommandInfo]] = sendRequest(_coconut.Annotated['_coconut.typing.Sequence[CommandInfo]', _coconut_type_expr_5], ["COMMAND",])  #582 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #582 (line in Coconut source)


__all__ = [  #585 (line in Coconut source)
    "inf",  #586 (line in Coconut source)
    "ClusterInfoResponse",  #587 (line in Coconut source)
    "ClusterInfoResponseState",  #588 (line in Coconut source)
    "OK",  #589 (line in Coconut source)
    "Down",  #590 (line in Coconut source)
    "clusterInfo",  #591 (line in Coconut source)
    "clusterMyshardid",  #592 (line in Coconut source)
    "ClusterNodesResponse",  #593 (line in Coconut source)
    "ClusterNodesResponseEntry",  #594 (line in Coconut source)
    "ClusterNodesResponseSlotSpec",  #595 (line in Coconut source)
    "ClusterNodesResponseSingleSlot",  #596 (line in Coconut source)
    "ClusterNodesResponseSlotRange",  #597 (line in Coconut source)
    "ClusterNodesResponseSlotImporting",  #598 (line in Coconut source)
    "ClusterNodesResponseSlotMigrating",  #599 (line in Coconut source)
    "clusterNodes",  #600 (line in Coconut source)
    "ClusterSlotsResponse",  #601 (line in Coconut source)
    "ClusterSlotsResponseEntry",  #602 (line in Coconut source)
    "ClusterSlotsNode",  #603 (line in Coconut source)
    "clusterSlots",  #604 (line in Coconut source)
    "ClusterSlotStatsMetric",  #605 (line in Coconut source)
    "ClusterSlotStatsKeyCount",  #606 (line in Coconut source)
    "ClusterSlotStatsCpuUsec",  #607 (line in Coconut source)
    "ClusterSlotStatsMemoryBytes",  #608 (line in Coconut source)
    "ClusterSlotStatsNetworkBytesIn",  #609 (line in Coconut source)
    "ClusterSlotStatsNetworkBytesOut",  #610 (line in Coconut source)
    "ClusterSlotStatsOrderByOpts",  #611 (line in Coconut source)
    "defaultClusterSlotStatsOrderByOpts",  #612 (line in Coconut source)
    "ClusterSlotStatsQuery",  #613 (line in Coconut source)
    "ClusterSlotStatsSlotsRange",  #614 (line in Coconut source)
    "ClusterSlotStatsOrderBy",  #615 (line in Coconut source)
    "ClusterSlotStatsResponse",  #616 (line in Coconut source)
    "ClusterSlotStatsResponseEntry",  #617 (line in Coconut source)
    "clusterSlotStats",  #618 (line in Coconut source)
    "clusterSlotStatsSlotsRange",  #619 (line in Coconut source)
    "clusterSlotStatsOrderBy",  #620 (line in Coconut source)
    "clusterSlotStatsOrderByOpts",  #621 (line in Coconut source)
    "ClusterMigrationSlotRange",  #622 (line in Coconut source)
    "ClusterMigrationTask",  #623 (line in Coconut source)
    "ClusterMigrationStatusResponse",  #624 (line in Coconut source)
    "clusterMigrationImport",  #625 (line in Coconut source)
    "clusterMigrationCancelId",  #626 (line in Coconut source)
    "clusterMigrationCancelAll",  #627 (line in Coconut source)
    "clusterMigrationStatus",  #628 (line in Coconut source)
    "clusterMigrationStatusAll",  #629 (line in Coconut source)
    "clusterMigrationStatusId",  #630 (line in Coconut source)
    "clusterSetSlotNode",  #631 (line in Coconut source)
    "clusterSetSlotStable",  #632 (line in Coconut source)
    "clusterSetSlotImporting",  #633 (line in Coconut source)
    "clusterSetSlotMigrating",  #634 (line in Coconut source)
    "clusterGetKeysInSlot",  #635 (line in Coconut source)
    "command"]  #636 (line in Coconut source)
