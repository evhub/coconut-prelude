#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x447b2d1b

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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



import re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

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


class ClusterInfoResponse(_coconut.typing.NamedTuple("ClusterInfoResponse", [("clusterInfoResponseState", 'ClusterInfoResponseState'), ("clusterInfoResponseSlotsAssigned", 'int'), ("clusterInfoResponseSlotsOK", 'int'), ("clusterInfoResponseSlotsPfail", 'int'), ("clusterInfoResponseSlotsFail", 'int'), ("clusterInfoResponseKnownNodes", 'int'), ("clusterInfoResponseSize", 'int'), ("clusterInfoResponseCurrentEpoch", 'int'), ("clusterInfoResponseMyEpoch", 'int'), ("clusterInfoResponseStatsMessagesSent", 'int'), ("clusterInfoResponseStatsMessagesReceived", 'int'), ("clusterInfoResponseTotalLinksBufferLimitExceeded", 'int'), ("clusterInfoResponseStatsMessagesPingSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPingReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPongSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPongReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMeetSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMeetReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesFailSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesFailReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthReqSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthReqReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthAckSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesAuthAckReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesUpdateSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesUpdateReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMfstartSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesMfstartReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesModuleSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesModuleReceived", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishshardSent", 'Maybe[int]'), ("clusterInfoResponseStatsMessagesPublishshardReceived", 'Maybe[int]')])):  #23 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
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
_coconut.class_named(_coconut_py_str('ClusterInfoResponseState'))(_coconut_union_ClusterInfoResponseState)  #108 (line in Coconut source)
class OK(_coconut_union_ClusterInfoResponseState, _coconut.collections.namedtuple("OK", ()), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ()  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    ClusterInfoResponseState = OK | Down  #108 (line in Coconut source)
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


class ClusterNodesResponse(_coconut.typing.NamedTuple("ClusterNodesResponse", [("clusterNodesResponseEntries", '_coconut.typing.Sequence[ClusterNodesResponseEntry]')])):  #132 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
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
            _coconut_match_set_name_text = _coconut_sentinel  #140 (line in Coconut source)
            text = _coconut_sentinel  #140 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bulk):  #140 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bulk, 'Bulk', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #140 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Just):  #140 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_2[0]  #140 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_0:  #140 (line in Coconut source)
            text = _coconut_match_set_name_text  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                try: assert _coconut.isinstance(r, Bulk)  #140 (line in Coconut source)
                finally: pass  #140 (line in Coconut source)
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


class ClusterNodesResponseEntry(_coconut.typing.NamedTuple("ClusterNodesResponseEntry", [("clusterNodesResponseNodeId", 'ByteString'), ("clusterNodesResponseNodeIp", 'ByteString'), ("clusterNodesResponseNodePort", 'int'), ("clusterNodesResponseNodeFlags", '_coconut.typing.Sequence[ByteString]'), ("clusterNodesResponseMasterId", 'Maybe[ByteString]'), ("clusterNodesResponsePingSent", 'int'), ("clusterNodesResponsePongReceived", 'int'), ("clusterNodesResponseConfigEpoch", 'int'), ("clusterNodesResponseLinkState", 'ByteString'), ("clusterNodesResponseSlots", '_coconut.typing.Sequence[ClusterNodesResponseSlotSpec]')])):  #185 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #185 (line in Coconut source)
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
_coconut.class_named(_coconut_py_str('ClusterNodesResponseSlotSpec'))(_coconut_union_ClusterNodesResponseSlotSpec)  #202 (line in Coconut source)
class ClusterNodesResponseSingleSlot(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.typing.NamedTuple("ClusterNodesResponseSingleSlot", [("slot", 'int')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('slot',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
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
class ClusterNodesResponseSlotRange(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.typing.NamedTuple("ClusterNodesResponseSlotRange", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #210 (line in Coconut source)
    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('start', 'end')  #210 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #210 (line in Coconut source)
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
class ClusterNodesResponseSlotImporting(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.typing.NamedTuple("ClusterNodesResponseSlotImporting", [("slot", 'int'), ("node", 'ByteString')]), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('slot', 'node')  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #211 (line in Coconut source)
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
class ClusterNodesResponseSlotMigrating(_coconut_union_ClusterNodesResponseSlotSpec, _coconut.typing.NamedTuple("ClusterNodesResponseSlotMigrating", [("slot", 'int'), ("node", 'ByteString')]), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('slot', 'node')  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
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
    ClusterNodesResponseSlotSpec = ClusterNodesResponseSingleSlot | ClusterNodesResponseSlotRange | ClusterNodesResponseSlotImporting | ClusterNodesResponseSlotMigrating  #202 (line in Coconut source)
else:  #202 (line in Coconut source)
    _coconut_union_ClusterNodesResponseSlotSpec.__union_variants__ = (ClusterNodesResponseSingleSlot, ClusterNodesResponseSlotRange, ClusterNodesResponseSlotImporting, ClusterNodesResponseSlotMigrating)  #202 (line in Coconut source)
    _coconut_union_ClusterNodesResponseSlotSpec.__union__ = _coconut_union_ClusterNodesResponseSlotSpec  #202 (line in Coconut source)
    ClusterNodesResponseSlotSpec = _coconut_union_ClusterNodesResponseSlotSpec  #202 (line in Coconut source)

clusterNodes: Returning[ClusterNodesResponse] = sendRequest(  #216 (line in Coconut source)
    ClusterNodesResponse, ["CLUSTER", "NODES"])  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #216 (line in Coconut source)


class ClusterSlotsResponse(_coconut.typing.NamedTuple("ClusterSlotsResponse", [("clusterSlotsResponseEntries", '_coconut.typing.Sequence[ClusterSlotsResponseEntry]')])):  #221 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        clusterSlotsResponseEntries: _coconut.typing.Sequence[ClusterSlotsResponseEntry]  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotsResponseEntries,) = _coconut.data_field_getters(1)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)

    @staticmethod  #225 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotsResponse]:  #226 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterSlotsResponseEntry]  #227 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ClusterSlotsResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterSlotsResponseEntry]', _coconut_type_expr_0], r))  #227 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotsResponseEntries',))  #226 (line in Coconut source)

class ClusterSlotsResponseEntry(_coconut.typing.NamedTuple("ClusterSlotsResponseEntry", [("clusterSlotsResponseEntryStartSlot", 'int'), ("clusterSlotsResponseEntryEndSlot", 'int'), ("clusterSlotsResponseEntryMaster", 'ClusterSlotsNode'), ("clusterSlotsResponseEntryReplicas", '_coconut.typing.Sequence[ClusterSlotsNode]')])):  #231 (line in Coconut source)
    """
    data ClusterSlotsResponseEntry = ClusterSlotsResponseEntry {..}
    """  #239 (line in Coconut source)

    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('clusterSlotsResponseEntryStartSlot', 'clusterSlotsResponseEntryEndSlot', 'clusterSlotsResponseEntryMaster', 'clusterSlotsResponseEntryReplicas')  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        clusterSlotsResponseEntryStartSlot: int  #231 (line in Coconut source)
        clusterSlotsResponseEntryEndSlot: int  #231 (line in Coconut source)
        clusterSlotsResponseEntryMaster: ClusterSlotsNode  #231 (line in Coconut source)
        clusterSlotsResponseEntryReplicas: _coconut.typing.Sequence[ClusterSlotsNode]  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotsResponseEntryStartSlot, clusterSlotsResponseEntryEndSlot, clusterSlotsResponseEntryMaster, clusterSlotsResponseEntryReplicas,) = _coconut.data_field_getters(4)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)

    @staticmethod  #241 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotsResponseEntry]:  #242 (line in Coconut source)
        _coconut_case_match_to_1 = r  #243 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_sentinel  #244 (line in Coconut source)
            _coconut_match_set_name_end = _coconut_sentinel  #244 (line in Coconut source)
            _coconut_match_set_name_master = _coconut_sentinel  #244 (line in Coconut source)
            _coconut_match_set_name_replicas = _coconut_sentinel  #244 (line in Coconut source)
            start = _coconut_sentinel  #244 (line in Coconut source)
            end = _coconut_sentinel  #244 (line in Coconut source)
            master = _coconut_sentinel  #244 (line in Coconut source)
            replicas = _coconut_sentinel  #244 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, MultiBulk):  #244 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #244 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #244 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_5[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5[0], _coconut.abc.Iterable))):  #244 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.list(_coconut_match_temp_5[0])  #244 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_6) >= 3:  #244 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6[0]  #244 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_6[1]  #244 (line in Coconut source)
                            _coconut_match_set_name_master = _coconut_match_temp_6[2]  #244 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_7, Integer)) and (_coconut.isinstance(_coconut_match_temp_8, Integer)):  #244 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_6[3:]  #244 (line in Coconut source)
                                if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #244 (line in Coconut source)
                                    _coconut_match_set_name_start = _coconut_match_temp_9[0]  #244 (line in Coconut source)
                                    _coconut_match_set_name_end = _coconut_match_temp_10[0]  #244 (line in Coconut source)
                                    _coconut_match_set_name_replicas = _coconut_match_temp_11  #244 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #244 (line in Coconut source)
        if _coconut_case_match_check_1:  #244 (line in Coconut source)
            start = _coconut_match_set_name_start  #244 (line in Coconut source)
            end = _coconut_match_set_name_end  #244 (line in Coconut source)
            master = _coconut_match_set_name_master  #244 (line in Coconut source)
            replicas = _coconut_match_set_name_replicas  #244 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_5[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_5[0], _coconut.str_like_types))):  #244 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([Integer(start), Integer(end), master, *replicas])):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #244 (line in Coconut source)
            _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterSlotsNode]  #245 (line in Coconut source)
            return _coconut_tail_call_of((bind))(decode(ClusterSlotsNode, master), (lambda node:  #245 (line in Coconut source)
                ((fmap)(_coconut_partial(ClusterSlotsResponseEntry, start, end, node),  #247 (line in Coconut source)
                decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterSlotsNode]', _coconut_type_expr_1], MultiBulk(Just(replicas)))))))  #246 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #249 (line in Coconut source)
            return _coconut_tail_call_of(Left)(r)  #250 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotsResponseEntryStartSlot', 'clusterSlotsResponseEntryEndSlot', 'clusterSlotsResponseEntryMaster', 'clusterSlotsResponseEntryReplicas'))  #250 (line in Coconut source)

class ClusterSlotsNode(_coconut.typing.NamedTuple("ClusterSlotsNode", [("clusterSlotsNodeIP", 'bytes'), ("clusterSlotsNodePort", 'int'), ("clusterSlotsNodeID", 'bytes')])):  #253 (line in Coconut source)
    """
    data ClusterSlotsNode = ClusterSlotsNode {..}
    """  #260 (line in Coconut source)


#: clusterSlots :: RedisCtx m f => m (f ClusterSlotsResponse)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('clusterSlotsNodeIP', 'clusterSlotsNodePort', 'clusterSlotsNodeID')  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        clusterSlotsNodeIP: bytes  #253 (line in Coconut source)
        clusterSlotsNodePort: int  #253 (line in Coconut source)
        clusterSlotsNodeID: bytes  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotsNodeIP, clusterSlotsNodePort, clusterSlotsNodeID,) = _coconut.data_field_getters(3)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotsNodeIP', 'clusterSlotsNodePort', 'clusterSlotsNodeID'))  #253 (line in Coconut source)

clusterSlots: Returning[ClusterSlotsResponse] = sendRequest(  #264 (line in Coconut source)
    ClusterSlotsResponse, ["CLUSTER", "SLOTS"])  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


class _coconut_union_ClusterSlotStatsMetric(_coconut.union_base):  #269 (line in Coconut source)
    """
    data ClusterSlotStatsMetric = ClusterSlotStatsKeyCount |
        ClusterSlotStatsCpuUsec | ClusterSlotStatsMemoryBytes |
        ClusterSlotStatsNetworkBytesIn | ClusterSlotStatsNetworkBytesOut
    """  #274 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    if TYPE_CHECKING:  #269 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClusterSlotStatsKeyCount], _coconut.typing.Type[ClusterSlotStatsCpuUsec], _coconut.typing.Type[ClusterSlotStatsMemoryBytes], _coconut.typing.Type[ClusterSlotStatsNetworkBytesIn], _coconut.typing.Type[ClusterSlotStatsNetworkBytesOut]], ...]]'  #269 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClusterSlotStatsMetric]]'  #269 (line in Coconut source)
    else:  #269 (line in Coconut source)
        _coconut_union_variants = ('ClusterSlotStatsKeyCount', 'ClusterSlotStatsCpuUsec', 'ClusterSlotStatsMemoryBytes', 'ClusterSlotStatsNetworkBytesIn', 'ClusterSlotStatsNetworkBytesOut')  #269 (line in Coconut source)

    if TYPE_CHECKING:  #282 (line in Coconut source)
        def __encode__(self: ClusterSlotStatsMetric) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #282 (line in Coconut source)
                if _coconut.isinstance(self, ClusterSlotStatsKeyCount) or _coconut.isinstance(self, ClusterSlotStatsCpuUsec) or _coconut.isinstance(self, ClusterSlotStatsMemoryBytes) or _coconut.isinstance(self, ClusterSlotStatsNetworkBytesIn) or _coconut.isinstance(self, ClusterSlotStatsNetworkBytesOut):  #282 (line in Coconut source)
                    pass  #282 (line in Coconut source)
                else:  #282 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #282 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsKeyCount):  #284 (line in Coconut source)
                return b"KEY-COUNT"  #284 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsCpuUsec):  #285 (line in Coconut source)
                return b"CPU-USEC"  #285 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsMemoryBytes):  #286 (line in Coconut source)
                return b"MEMORY-BYTES"  #286 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsNetworkBytesIn):  #287 (line in Coconut source)
                return b"NETWORK-BYTES-IN"  #287 (line in Coconut source)
            if _coconut.isinstance(self, ClusterSlotStatsNetworkBytesOut):  #288 (line in Coconut source)
                return b"NETWORK-BYTES-OUT"  #288 (line in Coconut source)


            raise _coconut.NotImplementedError  #282 (line in Coconut source)
    else:  #282 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #282 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #282 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #282 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #282 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
            if not _coconut_match_check_0:  #284 (line in Coconut source)
                if _coconut_match_args_len == 1:  #284 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #284 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, ClusterSlotStatsKeyCount):  #284 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ClusterSlotStatsKeyCount and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, ClusterSlotStatsKeyCount, 'ClusterSlotStatsKeyCount', 0)  #284 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #284 (line in Coconut source)
                            if not _coconut_match_kwargs:  #284 (line in Coconut source)
                                _coconut_match_check_0 = True  #284 (line in Coconut source)
                if _coconut_match_check_0:  #284 (line in Coconut source)

                    return b"KEY-COUNT"  #284 (line in Coconut source)

            if not _coconut_match_check_0:  #285 (line in Coconut source)
                if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ClusterSlotStatsCpuUsec):  #285 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ClusterSlotStatsCpuUsec and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, ClusterSlotStatsCpuUsec, 'ClusterSlotStatsCpuUsec', 0)  #285 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #285 (line in Coconut source)
                            if not _coconut_match_kwargs:  #285 (line in Coconut source)
                                _coconut_match_check_0 = True  #285 (line in Coconut source)
                if _coconut_match_check_0:  #285 (line in Coconut source)

                    return b"CPU-USEC"  #285 (line in Coconut source)

            if not _coconut_match_check_0:  #286 (line in Coconut source)
                if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #286 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ClusterSlotStatsMemoryBytes):  #286 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ClusterSlotStatsMemoryBytes and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, ClusterSlotStatsMemoryBytes, 'ClusterSlotStatsMemoryBytes', 0)  #286 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #286 (line in Coconut source)
                            if not _coconut_match_kwargs:  #286 (line in Coconut source)
                                _coconut_match_check_0 = True  #286 (line in Coconut source)
                if _coconut_match_check_0:  #286 (line in Coconut source)

                    return b"MEMORY-BYTES"  #286 (line in Coconut source)

            if not _coconut_match_check_0:  #287 (line in Coconut source)
                if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #287 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, ClusterSlotStatsNetworkBytesIn):  #287 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ClusterSlotStatsNetworkBytesIn and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, ClusterSlotStatsNetworkBytesIn, 'ClusterSlotStatsNetworkBytesIn', 0)  #287 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #287 (line in Coconut source)
                            if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                _coconut_match_check_0 = True  #287 (line in Coconut source)
                if _coconut_match_check_0:  #287 (line in Coconut source)

                    return b"NETWORK-BYTES-IN"  #287 (line in Coconut source)

            if not _coconut_match_check_0:  #288 (line in Coconut source)
                if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #288 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, ClusterSlotStatsNetworkBytesOut):  #288 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ClusterSlotStatsNetworkBytesOut and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, ClusterSlotStatsNetworkBytesOut, 'ClusterSlotStatsNetworkBytesOut', 0)  #288 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #288 (line in Coconut source)
                            if not _coconut_match_kwargs:  #288 (line in Coconut source)
                                _coconut_match_check_0 = True  #288 (line in Coconut source)
                if _coconut_match_check_0:  #288 (line in Coconut source)

                    return b"NETWORK-BYTES-OUT"  #288 (line in Coconut source)



            if _coconut_match_check_0 is False:  #282 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #269 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ClusterSlotStatsMetric'))(_coconut_union_ClusterSlotStatsMetric)  #269 (line in Coconut source)
class ClusterSlotStatsKeyCount(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsKeyCount", ()), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ()  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)

class ClusterSlotStatsCpuUsec(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsCpuUsec", ()), _coconut.union_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ()  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)

class ClusterSlotStatsMemoryBytes(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsMemoryBytes", ()), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ()  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)

class ClusterSlotStatsNetworkBytesIn(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsNetworkBytesIn", ()), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ()  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)

class ClusterSlotStatsNetworkBytesOut(_coconut_union_ClusterSlotStatsMetric, _coconut.collections.namedtuple("ClusterSlotStatsNetworkBytesOut", ()), _coconut.union_variant):  #279 (line in Coconut source)
    __slots__ = ()  #279 (line in Coconut source)
    _coconut_is_data = True  #279 (line in Coconut source)
    __match_args__ = ()  #279 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #279 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #279 (line in Coconut source)
    def __eq__(self, other):  #279 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #279 (line in Coconut source)
    def __hash__(self):  #279 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #279 (line in Coconut source)
    if not TYPE_CHECKING:  #279 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #279 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #279 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #279 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #279 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #279 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #279 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    ClusterSlotStatsMetric = ClusterSlotStatsKeyCount | ClusterSlotStatsCpuUsec | ClusterSlotStatsMemoryBytes | ClusterSlotStatsNetworkBytesIn | ClusterSlotStatsNetworkBytesOut  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    _coconut_union_ClusterSlotStatsMetric.__union_variants__ = (ClusterSlotStatsKeyCount, ClusterSlotStatsCpuUsec, ClusterSlotStatsMemoryBytes, ClusterSlotStatsNetworkBytesIn, ClusterSlotStatsNetworkBytesOut)  #269 (line in Coconut source)
    _coconut_union_ClusterSlotStatsMetric.__union__ = _coconut_union_ClusterSlotStatsMetric  #269 (line in Coconut source)
    ClusterSlotStatsMetric = _coconut_union_ClusterSlotStatsMetric  #269 (line in Coconut source)

class ClusterSlotStatsOrderByOpts(_coconut.typing.NamedTuple("ClusterSlotStatsOrderByOpts", [("clusterSlotStatsOrderByLimit", 'Maybe[int]'), ("clusterSlotStatsOrderByDirection", 'SortOrder')])):  #291 (line in Coconut source)
    """
    data ClusterSlotStatsOrderByOpts = ClusterSlotStatsOrderByOpts {..}
    """  #297 (line in Coconut source)


#: defaultClusterSlotStatsOrderByOpts :: ClusterSlotStatsOrderByOpts
    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ('clusterSlotStatsOrderByLimit', 'clusterSlotStatsOrderByDirection')  #291 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #291 (line in Coconut source)
    def __eq__(self, other):  #291 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #291 (line in Coconut source)
    def __hash__(self):  #291 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        clusterSlotStatsOrderByLimit: Maybe[int]  #291 (line in Coconut source)
        clusterSlotStatsOrderByDirection: SortOrder  #291 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #291 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #291 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #291 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #291 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #291 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotStatsOrderByLimit, clusterSlotStatsOrderByDirection,) = _coconut.data_field_getters(2)  #291 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #291 (line in Coconut source)
    def __new__(cls,  #291 (line in Coconut source)
        clusterSlotStatsOrderByLimit: Maybe[int]=nothing,  #292 (line in Coconut source)
        clusterSlotStatsOrderByDirection: SortOrder=Desc()):  #293 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (clusterSlotStatsOrderByLimit, clusterSlotStatsOrderByDirection))  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #291 (line in Coconut source)
        _field_defaults = {"clusterSlotStatsOrderByLimit": __new__.__defaults__[0], "clusterSlotStatsOrderByDirection": __new__.__defaults__[1]}  #291 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotStatsOrderByLimit', 'clusterSlotStatsOrderByDirection'))  #291 (line in Coconut source)

defaultClusterSlotStatsOrderByOpts: ClusterSlotStatsOrderByOpts = (  #301 (line in Coconut source)
    ClusterSlotStatsOrderByOpts())  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #301 (line in Coconut source)
    _coconut.globals())  #302 (line in Coconut source)


class _coconut_union_ClusterSlotStatsQuery(_coconut.union_base):  #306 (line in Coconut source)
    """
    data ClusterSlotStatsQuery = ClusterSlotStatsSlotsRange Integer Integer |
        ClusterSlotStatsOrderBy ClusterSlotStatsMetric ClusterSlotStatsOrderByOpts
    """  #310 (line in Coconut source)
    __slots__ = ()  #306 (line in Coconut source)
    if TYPE_CHECKING:  #306 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ClusterSlotStatsSlotsRange], _coconut.typing.Type[ClusterSlotStatsOrderBy]], ...]]'  #306 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClusterSlotStatsQuery]]'  #306 (line in Coconut source)
    else:  #306 (line in Coconut source)
        _coconut_union_variants = ('ClusterSlotStatsSlotsRange', 'ClusterSlotStatsOrderBy')  #306 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ClusterSlotStatsQuery'))(_coconut_union_ClusterSlotStatsQuery)  #306 (line in Coconut source)
class ClusterSlotStatsSlotsRange(_coconut_union_ClusterSlotStatsQuery, _coconut.typing.NamedTuple("ClusterSlotStatsSlotsRange", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #311 (line in Coconut source)
    __slots__ = ()  #311 (line in Coconut source)
    _coconut_is_data = True  #311 (line in Coconut source)
    __match_args__ = ('start', 'end')  #311 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #311 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #311 (line in Coconut source)
    def __eq__(self, other):  #311 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #311 (line in Coconut source)
    def __hash__(self):  #311 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #311 (line in Coconut source)
    if not TYPE_CHECKING:  #311 (line in Coconut source)
        start: int  #311 (line in Coconut source)
        end: int  #311 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #311 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #311 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #311 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #311 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #311 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #311 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #311 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #311 (line in Coconut source)
class ClusterSlotStatsOrderBy(_coconut_union_ClusterSlotStatsQuery, _coconut.typing.NamedTuple("ClusterSlotStatsOrderBy", [("metric", 'ClusterSlotStatsMetric'), ("opts", 'ClusterSlotStatsOrderByOpts')]), _coconut.union_variant):  #312 (line in Coconut source)
    __slots__ = ()  #312 (line in Coconut source)
    _coconut_is_data = True  #312 (line in Coconut source)
    __match_args__ = ('metric', 'opts')  #312 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #312 (line in Coconut source)
    def __eq__(self, other):  #312 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #312 (line in Coconut source)
    def __hash__(self):  #312 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #312 (line in Coconut source)
    if not TYPE_CHECKING:  #312 (line in Coconut source)
        metric: ClusterSlotStatsMetric  #312 (line in Coconut source)
        opts: ClusterSlotStatsOrderByOpts  #312 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #312 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #312 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #312 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #312 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #312 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (metric, opts,) = _coconut.data_field_getters(2)  #312 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #312 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('metric', 'opts'))  #312 (line in Coconut source)


if TYPE_CHECKING:  #306 (line in Coconut source)
    ClusterSlotStatsQuery = ClusterSlotStatsSlotsRange | ClusterSlotStatsOrderBy  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    _coconut_union_ClusterSlotStatsQuery.__union_variants__ = (ClusterSlotStatsSlotsRange, ClusterSlotStatsOrderBy)  #306 (line in Coconut source)
    _coconut_union_ClusterSlotStatsQuery.__union__ = _coconut_union_ClusterSlotStatsQuery  #306 (line in Coconut source)
    ClusterSlotStatsQuery = _coconut_union_ClusterSlotStatsQuery  #306 (line in Coconut source)

class ClusterSlotStatsResponse(_coconut.typing.NamedTuple("ClusterSlotStatsResponse", [("clusterSlotStatsResponseEntries", '_coconut.typing.Sequence[ClusterSlotStatsResponseEntry]')])):  #318 (line in Coconut source)
    """
    data ClusterSlotStatsResponse = ClusterSlotStatsResponse {..}
    """  #323 (line in Coconut source)
    __slots__ = ()  #318 (line in Coconut source)
    _coconut_is_data = True  #318 (line in Coconut source)
    __match_args__ = ('clusterSlotStatsResponseEntries',)  #318 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #318 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #318 (line in Coconut source)
    def __eq__(self, other):  #318 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #318 (line in Coconut source)
    def __hash__(self):  #318 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #318 (line in Coconut source)
    if not TYPE_CHECKING:  #318 (line in Coconut source)
        clusterSlotStatsResponseEntries: _coconut.typing.Sequence[ClusterSlotStatsResponseEntry]  #318 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #318 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #318 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #318 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #318 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #318 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotStatsResponseEntries,) = _coconut.data_field_getters(1)  #318 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #318 (line in Coconut source)

    @staticmethod  #324 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotStatsResponse]:  #325 (line in Coconut source)
        _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterSlotStatsResponseEntry]  #326 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ClusterSlotStatsResponse,  #327 (line in Coconut source)
            decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterSlotStatsResponseEntry]', _coconut_type_expr_2], r))  #326 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotStatsResponseEntries',))  #325 (line in Coconut source)

class ClusterSlotStatsResponseEntry(_coconut.typing.NamedTuple("ClusterSlotStatsResponseEntry", [("clusterSlotStatsResponseEntrySlot", 'int'), ("clusterSlotStatsResponseEntryKeyCount", 'Maybe[int]'), ("clusterSlotStatsResponseEntryCpuUsec", 'Maybe[int]'), ("clusterSlotStatsResponseEntryMemoryBytes", 'Maybe[int]'), ("clusterSlotStatsResponseEntryNetworkBytesIn", 'Maybe[int]'), ("clusterSlotStatsResponseEntryNetworkBytesOut", 'Maybe[int]')])):  #331 (line in Coconut source)
    """
    data ClusterSlotStatsResponseEntry = ClusterSlotStatsResponseEntry {..}
    """  #341 (line in Coconut source)

    __slots__ = ()  #331 (line in Coconut source)
    _coconut_is_data = True  #331 (line in Coconut source)
    __match_args__ = ('clusterSlotStatsResponseEntrySlot', 'clusterSlotStatsResponseEntryKeyCount', 'clusterSlotStatsResponseEntryCpuUsec', 'clusterSlotStatsResponseEntryMemoryBytes', 'clusterSlotStatsResponseEntryNetworkBytesIn', 'clusterSlotStatsResponseEntryNetworkBytesOut')  #331 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #331 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #331 (line in Coconut source)
    def __eq__(self, other):  #331 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #331 (line in Coconut source)
    def __hash__(self):  #331 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #331 (line in Coconut source)
    if not TYPE_CHECKING:  #331 (line in Coconut source)
        clusterSlotStatsResponseEntrySlot: int  #331 (line in Coconut source)
        clusterSlotStatsResponseEntryKeyCount: Maybe[int]  #331 (line in Coconut source)
        clusterSlotStatsResponseEntryCpuUsec: Maybe[int]  #331 (line in Coconut source)
        clusterSlotStatsResponseEntryMemoryBytes: Maybe[int]  #331 (line in Coconut source)
        clusterSlotStatsResponseEntryNetworkBytesIn: Maybe[int]  #331 (line in Coconut source)
        clusterSlotStatsResponseEntryNetworkBytesOut: Maybe[int]  #331 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #331 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #331 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #331 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #331 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #331 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterSlotStatsResponseEntrySlot, clusterSlotStatsResponseEntryKeyCount, clusterSlotStatsResponseEntryCpuUsec, clusterSlotStatsResponseEntryMemoryBytes, clusterSlotStatsResponseEntryNetworkBytesIn, clusterSlotStatsResponseEntryNetworkBytesOut,) = _coconut.data_field_getters(6)  #331 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #331 (line in Coconut source)

    @staticmethod  #343 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterSlotStatsResponseEntry]:  #344 (line in Coconut source)
        _coconut_case_match_to_2 = r  #345 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #346 (line in Coconut source)
        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_match_set_name_slot = _coconut_sentinel  #346 (line in Coconut source)
            _coconut_match_set_name_metrics = _coconut_sentinel  #346 (line in Coconut source)
            slot = _coconut_sentinel  #346 (line in Coconut source)
            metrics = _coconut_sentinel  #346 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, MultiBulk):  #346 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_2, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #346 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_temp_22[0]  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Just):  #346 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Just, 'Just', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #346 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24[0]  #346 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #346 (line in Coconut source)
                            _coconut_match_set_name_slot = _coconut_match_temp_25[0]  #346 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #346 (line in Coconut source)
                            _coconut_match_set_name_metrics = _coconut_match_temp_25[1]  #346 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, Integer):  #346 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Integer, 'Integer', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #346 (line in Coconut source)
                                    _coconut_case_match_check_2 = True  #346 (line in Coconut source)
        if _coconut_case_match_check_2:  #346 (line in Coconut source)
            slot = _coconut_match_set_name_slot  #346 (line in Coconut source)
            metrics = _coconut_match_set_name_metrics  #346 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #346 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([Integer(_) as slot, metrics])):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #346 (line in Coconut source)
            return _coconut_tail_call_of((bind))(namedReplies(metrics),  #347 (line in Coconut source)
                (lambda found: record(  #348 (line in Coconut source)
                    ClusterSlotStatsResponseEntry, _METRICS, found | {b"slot": slot})))  #349 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #352 (line in Coconut source)
            return _coconut_tail_call_of(record)(ClusterSlotStatsResponseEntry, _METRICS, r)  #353 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterSlotStatsResponseEntrySlot', 'clusterSlotStatsResponseEntryKeyCount', 'clusterSlotStatsResponseEntryCpuUsec', 'clusterSlotStatsResponseEntryMemoryBytes', 'clusterSlotStatsResponseEntryNetworkBytesIn', 'clusterSlotStatsResponseEntryNetworkBytesOut'))  #353 (line in Coconut source)

_METRICS = (  #356 (line in Coconut source)
    "slot",  #357 (line in Coconut source)
    "key-count",  #358 (line in Coconut source)
    "cpu-usec",  #359 (line in Coconut source)
    "memory-bytes",  #360 (line in Coconut source)
    "network-bytes-in",  #361 (line in Coconut source)
    "network-bytes-out")  #362 (line in Coconut source)


if TYPE_CHECKING:  #366 (line in Coconut source)
    def _clusterSlotStatsQueryArgs(query: ClusterSlotStatsQuery) -> T.List[T.Any]:  #366 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #366 (line in Coconut source)
            if _coconut.isinstance(query, ClusterSlotStatsSlotsRange) or _coconut.isinstance(query, ClusterSlotStatsOrderBy):  #366 (line in Coconut source)
                pass  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(query)  #366 (line in Coconut source)
        if _coconut.isinstance(query, ClusterSlotStatsSlotsRange):  #368 (line in Coconut source)
            start = query.start  #368 (line in Coconut source)
            end = query.end  #368 (line in Coconut source)
            return ["SLOTSRANGE", start, end]  #368 (line in Coconut source)
        if _coconut.isinstance(query, ClusterSlotStatsOrderBy):  #369 (line in Coconut source)
            metric = query.metric  #369 (line in Coconut source)
            opts = query.opts  #370 (line in Coconut source)
            return ["ORDERBY",  #370 (line in Coconut source)
                metric,  #371 (line in Coconut source)
                *option(opts.clusterSlotStatsOrderByLimit, "LIMIT"),  #372 (line in Coconut source)
                opts.clusterSlotStatsOrderByDirection]  #373 (line in Coconut source)


        raise _coconut.NotImplementedError  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    @_coconut_match_params('1 query', {"query": 'ClusterSlotStatsQuery', "return": 'T.List[T.Any]'})  #366 (line in Coconut source)
    def _clusterSlotStatsQueryArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #366 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
        if not _coconut_match_check_1:  #368 (line in Coconut source)
            if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, ClusterSlotStatsSlotsRange):  #368 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is ClusterSlotStatsSlotsRange and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, ClusterSlotStatsSlotsRange, 'ClusterSlotStatsSlotsRange', 2)  #368 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_29[0]  #368 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_29[1]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_1 = True  #368 (line in Coconut source)
            if _coconut_match_check_1:  #368 (line in Coconut source)
                start = _coconut_match_set_name_start  #368 (line in Coconut source)
                end = _coconut_match_set_name_end  #368 (line in Coconut source)

                return ["SLOTSRANGE", start, end]  #368 (line in Coconut source)

        if not _coconut_match_check_1:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, ClusterSlotStatsOrderBy):  #369 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is ClusterSlotStatsOrderBy and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, ClusterSlotStatsOrderBy, 'ClusterSlotStatsOrderBy', 2)  #369 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #369 (line in Coconut source)
                        _coconut_match_set_name_metric = _coconut_match_temp_31[0]  #369 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_31[1]  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_1 = True  #369 (line in Coconut source)
            if _coconut_match_check_1:  #369 (line in Coconut source)
                metric = _coconut_match_set_name_metric  #369 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #369 (line in Coconut source)

                return ["ORDERBY",  #370 (line in Coconut source)
                    metric,  #371 (line in Coconut source)
                    *option(opts.clusterSlotStatsOrderByLimit, "LIMIT"),  #372 (line in Coconut source)
                    opts.clusterSlotStatsOrderByDirection]  #373 (line in Coconut source)



        if _coconut_match_check_1 is False:  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clusterSlotStatsQueryArgs', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)




@_coconut_tco  #377 (line in Coconut source)
def clusterSlotStats(  #377 (line in Coconut source)
    query: ClusterSlotStatsQuery  #378 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #379 (line in Coconut source)
    """
    clusterSlotStats :: RedisCtx m f => ClusterSlotStatsQuery -> m (f ClusterSlotStatsResponse)
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #383 (line in Coconut source)
        ClusterSlotStatsResponse,  #384 (line in Coconut source)
        ["CLUSTER", "SLOT-STATS", *_clusterSlotStatsQueryArgs(query)])  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStats)  #377 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def clusterSlotStatsSlotsRange(  #389 (line in Coconut source)
    startSlot: int,  #390 (line in Coconut source)
    endSlot: int  #391 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #392 (line in Coconut source)
    """
    clusterSlotStatsSlotsRange :: RedisCtx m f => Integer -> Integer -> m (f ClusterSlotStatsResponse)
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(clusterSlotStats)(ClusterSlotStatsSlotsRange(startSlot, endSlot))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStatsSlotsRange)  #389 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def clusterSlotStatsOrderBy(  #399 (line in Coconut source)
    metric: ClusterSlotStatsMetric  #400 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #401 (line in Coconut source)
    """
    clusterSlotStatsOrderBy :: RedisCtx m f => ClusterSlotStatsMetric -> m (f ClusterSlotStatsResponse)
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(clusterSlotStatsOrderByOpts)(metric, defaultClusterSlotStatsOrderByOpts)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStatsOrderBy)  #399 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def clusterSlotStatsOrderByOpts(  #408 (line in Coconut source)
    metric: ClusterSlotStatsMetric,  #409 (line in Coconut source)
    opts: ClusterSlotStatsOrderByOpts  #410 (line in Coconut source)
    ) -> Returning[ClusterSlotStatsResponse]:  #411 (line in Coconut source)
    """
    clusterSlotStatsOrderByOpts :: RedisCtx m f => ClusterSlotStatsMetric ->
        ClusterSlotStatsOrderByOpts -> m (f ClusterSlotStatsResponse)
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(clusterSlotStats)(ClusterSlotStatsOrderBy(metric, opts))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSlotStatsOrderByOpts)  #408 (line in Coconut source)


class ClusterMigrationSlotRange(_coconut.typing.NamedTuple("ClusterMigrationSlotRange", [("clusterMigrationSlotRangeStart", 'int'), ("clusterMigrationSlotRangeEnd", 'int')])):  #419 (line in Coconut source)
    """
    data ClusterMigrationSlotRange = ClusterMigrationSlotRange {..}
    """  #425 (line in Coconut source)


    __slots__ = ()  #419 (line in Coconut source)
    _coconut_is_data = True  #419 (line in Coconut source)
    __match_args__ = ('clusterMigrationSlotRangeStart', 'clusterMigrationSlotRangeEnd')  #419 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #419 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #419 (line in Coconut source)
    def __eq__(self, other):  #419 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #419 (line in Coconut source)
    def __hash__(self):  #419 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #419 (line in Coconut source)
    if not TYPE_CHECKING:  #419 (line in Coconut source)
        clusterMigrationSlotRangeStart: int  #419 (line in Coconut source)
        clusterMigrationSlotRangeEnd: int  #419 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #419 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #419 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #419 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #419 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #419 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterMigrationSlotRangeStart, clusterMigrationSlotRangeEnd,) = _coconut.data_field_getters(2)  #419 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #419 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterMigrationSlotRangeStart', 'clusterMigrationSlotRangeEnd'))  #419 (line in Coconut source)

class ClusterMigrationTask(_coconut.typing.NamedTuple("ClusterMigrationTask", [("clusterMigrationTaskId", 'bytes'), ("clusterMigrationTaskSlots", '_coconut.typing.Sequence[ClusterMigrationSlotRange]'), ("clusterMigrationTaskSource", 'Maybe[bytes]'), ("clusterMigrationTaskDest", 'Maybe[bytes]'), ("clusterMigrationTaskOperation", 'Maybe[bytes]'), ("clusterMigrationTaskState", 'Maybe[bytes]'), ("clusterMigrationTaskLastError", 'Maybe[bytes]'), ("clusterMigrationTaskRetries", 'Maybe[int]'), ("clusterMigrationTaskCreateTime", 'Maybe[int]'), ("clusterMigrationTaskStartTime", 'Maybe[int]'), ("clusterMigrationTaskEndTime", 'Maybe[int]'), ("clusterMigrationTaskWritePauseMs", 'Maybe[int]')])):  #428 (line in Coconut source)
    """
    data ClusterMigrationTask = ClusterMigrationTask {..}
    """  #444 (line in Coconut source)

    __slots__ = ()  #428 (line in Coconut source)
    _coconut_is_data = True  #428 (line in Coconut source)
    __match_args__ = ('clusterMigrationTaskId', 'clusterMigrationTaskSlots', 'clusterMigrationTaskSource', 'clusterMigrationTaskDest', 'clusterMigrationTaskOperation', 'clusterMigrationTaskState', 'clusterMigrationTaskLastError', 'clusterMigrationTaskRetries', 'clusterMigrationTaskCreateTime', 'clusterMigrationTaskStartTime', 'clusterMigrationTaskEndTime', 'clusterMigrationTaskWritePauseMs')  #428 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #428 (line in Coconut source)
    def __eq__(self, other):  #428 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #428 (line in Coconut source)
    def __hash__(self):  #428 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #428 (line in Coconut source)
    if not TYPE_CHECKING:  #428 (line in Coconut source)
        clusterMigrationTaskId: bytes  #428 (line in Coconut source)
        clusterMigrationTaskSlots: _coconut.typing.Sequence[ClusterMigrationSlotRange]  #428 (line in Coconut source)
        clusterMigrationTaskSource: Maybe[bytes]  #428 (line in Coconut source)
        clusterMigrationTaskDest: Maybe[bytes]  #428 (line in Coconut source)
        clusterMigrationTaskOperation: Maybe[bytes]  #428 (line in Coconut source)
        clusterMigrationTaskState: Maybe[bytes]  #428 (line in Coconut source)
        clusterMigrationTaskLastError: Maybe[bytes]  #428 (line in Coconut source)
        clusterMigrationTaskRetries: Maybe[int]  #428 (line in Coconut source)
        clusterMigrationTaskCreateTime: Maybe[int]  #428 (line in Coconut source)
        clusterMigrationTaskStartTime: Maybe[int]  #428 (line in Coconut source)
        clusterMigrationTaskEndTime: Maybe[int]  #428 (line in Coconut source)
        clusterMigrationTaskWritePauseMs: Maybe[int]  #428 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #428 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #428 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #428 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #428 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #428 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterMigrationTaskId, clusterMigrationTaskSlots, clusterMigrationTaskSource, clusterMigrationTaskDest, clusterMigrationTaskOperation, clusterMigrationTaskState, clusterMigrationTaskLastError, clusterMigrationTaskRetries, clusterMigrationTaskCreateTime, clusterMigrationTaskStartTime, clusterMigrationTaskEndTime, clusterMigrationTaskWritePauseMs,) = _coconut.data_field_getters(12)  #428 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #428 (line in Coconut source)

    @staticmethod  #446 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterMigrationTask]:  #447 (line in Coconut source)
# (what's empty isn't known)
        _coconut_case_match_to_3 = r  #449 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #450 (line in Coconut source)
        if TYPE_CHECKING:  #450 (line in Coconut source)
            _coconut_match_set_name_nested = _coconut_sentinel  #450 (line in Coconut source)
            nested = _coconut_sentinel  #450 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, MultiBulk):  #450 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_3, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #450 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #450 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_temp_32[0]  #450 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Just):  #450 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1)  # type: _coconut_matched_fields  #450 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #450 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #450 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 1):  #450 (line in Coconut source)
                            _coconut_match_set_name_nested = _coconut_match_temp_35[0]  #450 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35[0]  #450 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_36, MultiBulk):  #450 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #450 (line in Coconut source)
                                if _coconut_match_temp_37 is not None:  #450 (line in Coconut source)
                                    _coconut_case_match_check_3 = True  #450 (line in Coconut source)
        if _coconut_case_match_check_3:  #450 (line in Coconut source)
            nested = _coconut_match_set_name_nested  #450 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #450 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case MultiBulk(Just([MultiBulk(_) as nested])):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #450 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #450 (line in Coconut source)
            return _coconut_tail_call_of(decode)(ClusterMigrationTask, nested)  #451 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #452 (line in Coconut source)
            return _coconut_tail_call_of((bind))(namedReplies(r), (lambda found: record(  #453 (line in Coconut source)
                ClusterMigrationTask,  #454 (line in Coconut source)
                _MIGRATION,  #455 (line in Coconut source)
                {b"slots": MultiBulk(Just([]))} | {  #456 (line in Coconut source)
                    name: value  #457 (line in Coconut source)
                    for name, value in found.items()  #458 (line in Coconut source)
                    if value != Bulk(Just(b""))})))  #459 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterMigrationTaskId', 'clusterMigrationTaskSlots', 'clusterMigrationTaskSource', 'clusterMigrationTaskDest', 'clusterMigrationTaskOperation', 'clusterMigrationTaskState', 'clusterMigrationTaskLastError', 'clusterMigrationTaskRetries', 'clusterMigrationTaskCreateTime', 'clusterMigrationTaskStartTime', 'clusterMigrationTaskEndTime', 'clusterMigrationTaskWritePauseMs'))  #453 (line in Coconut source)

_MIGRATION = (  #464 (line in Coconut source)
    "id",  #465 (line in Coconut source)
    "slots",  #466 (line in Coconut source)
    "source",  #467 (line in Coconut source)
    "dest",  #468 (line in Coconut source)
    "operation",  #469 (line in Coconut source)
    "state",  #470 (line in Coconut source)
    "last_error",  #471 (line in Coconut source)
    "retries",  #472 (line in Coconut source)
    "create_time",  #473 (line in Coconut source)
    "start_time",  #474 (line in Coconut source)
    "end_time",  #475 (line in Coconut source)
    "write_pause_ms")  #476 (line in Coconut source)


class ClusterMigrationStatusResponse(_coconut.typing.NamedTuple("ClusterMigrationStatusResponse", [("clusterMigrationStatusTasks", '_coconut.typing.Sequence[ClusterMigrationTask]')])):  #480 (line in Coconut source)
    """
    data ClusterMigrationStatusResponse = ClusterMigrationStatusResponse {..}
    """  #483 (line in Coconut source)
    __slots__ = ()  #480 (line in Coconut source)
    _coconut_is_data = True  #480 (line in Coconut source)
    __match_args__ = ('clusterMigrationStatusTasks',)  #480 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #480 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #480 (line in Coconut source)
    def __eq__(self, other):  #480 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #480 (line in Coconut source)
    def __hash__(self):  #480 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #480 (line in Coconut source)
    if not TYPE_CHECKING:  #480 (line in Coconut source)
        clusterMigrationStatusTasks: _coconut.typing.Sequence[ClusterMigrationTask]  #480 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #480 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #480 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #480 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #480 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #480 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (clusterMigrationStatusTasks,) = _coconut.data_field_getters(1)  #480 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #480 (line in Coconut source)

    @staticmethod  #484 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ClusterMigrationStatusResponse]:  #485 (line in Coconut source)
        _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[ClusterMigrationTask]  #486 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ClusterMigrationStatusResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[ClusterMigrationTask]', _coconut_type_expr_3], r))  #486 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('clusterMigrationStatusTasks',))  #485 (line in Coconut source)

@_coconut_tco  #490 (line in Coconut source)
def clusterMigrationImport(slotRanges: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])]) -> Returning[bytes]:  #490 (line in Coconut source)
    """
    clusterMigrationImport :: RedisCtx m f => NonEmpty (Integer, Integer) -> m (f ByteString)
    -- starts an atomic slot migration import task on the current node
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["CLUSTER", "MIGRATION", "IMPORT", *flatten(slotRanges)])  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterMigrationImport)  #490 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def clusterMigrationCancelId(taskId: ByteString) -> Returning[int]:  #498 (line in Coconut source)
    """
    clusterMigrationCancelId :: RedisCtx m f => ByteString -> m (f Integer)
    -- cancels an ongoing migration task by task ID
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["CLUSTER", "MIGRATION", "CANCEL", "ID", taskId])  #503 (line in Coconut source)


#: clusterMigrationCancelAll :: RedisCtx m f => m (f Integer)
#:  -- cancels all ongoing migration tasks
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterMigrationCancelId)  #498 (line in Coconut source)


clusterMigrationCancelAll: Returning[int] = sendRequest(  #508 (line in Coconut source)
    int, ["CLUSTER", "MIGRATION", "CANCEL", "ALL"])  #509 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #508 (line in Coconut source)


#: clusterMigrationStatus :: RedisCtx m f => m (f ClusterMigrationStatusResponse)
#:  -- returns the status of current and completed atomic slot migration tasks
clusterMigrationStatus: Returning[ClusterMigrationStatusResponse] = sendRequest(  #515 (line in Coconut source)
    ClusterMigrationStatusResponse, ["CLUSTER", "MIGRATION", "STATUS"])  #516 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #515 (line in Coconut source)


#: clusterMigrationStatusAll :: RedisCtx m f => m (f ClusterMigrationStatusResponse)
#:  -- returns the status of all current and completed atomic slot migration tasks
clusterMigrationStatusAll: Returning[ClusterMigrationStatusResponse] = sendRequest(  #522 (line in Coconut source)
    ClusterMigrationStatusResponse, ["CLUSTER", "MIGRATION", "STATUS", "ALL"])  #523 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #522 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def clusterMigrationStatusId(  #527 (line in Coconut source)
    taskId: ByteString  #528 (line in Coconut source)
    ) -> Returning[ClusterMigrationStatusResponse]:  #529 (line in Coconut source)
    """
    clusterMigrationStatusId :: RedisCtx m f => ByteString -> m (f ClusterMigrationStatusResponse)
    -- returns the status of a specific atomic slot migration task
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #534 (line in Coconut source)
        ClusterMigrationStatusResponse, ["CLUSTER", "MIGRATION", "STATUS", "ID", taskId])  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterMigrationStatusId)  #527 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def clusterSetSlotNode(slot: int, node: ByteString) -> Returning[Status]:  #539 (line in Coconut source)
    """
    clusterSetSlotNode :: RedisCtx m f => Integer -> ByteString -> m (f Status)
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "NODE", node])  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotNode)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def clusterSetSlotStable(slot: int) -> Returning[Status]:  #546 (line in Coconut source)
    """
    clusterSetSlotStable :: RedisCtx m f => Integer -> m (f Status)
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "STABLE"])  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotStable)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def clusterSetSlotImporting(slot: int, sourceNodeId: ByteString) -> Returning[Status]:  #553 (line in Coconut source)
    """
    clusterSetSlotImporting :: RedisCtx m f => Integer -> ByteString -> m (f Status)
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "IMPORTING", sourceNodeId])  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotImporting)  #553 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def clusterSetSlotMigrating(  #560 (line in Coconut source)
    slot: int,  #561 (line in Coconut source)
    destinationNodeId: ByteString  #562 (line in Coconut source)
    ) -> Returning[Status]:  #563 (line in Coconut source)
    """
    clusterSetSlotMigrating :: RedisCtx m f => Integer -> ByteString -> m (f Status)
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["CLUSTER", "SETSLOT", slot, "MIGRATING", destinationNodeId])  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterSetSlotMigrating)  #560 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def clusterGetKeysInSlot(slot: int, count: int) -> Returning[_coconut.typing.Sequence[bytes]]:  #570 (line in Coconut source)
    """
    clusterGetKeysInSlot :: RedisCtx m f => Integer -> Integer -> m (f [ByteString])
    """  #573 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #574 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_4], ["CLUSTER", "GETKEYSINSLOT", slot, count])  #574 (line in Coconut source)


#: command :: RedisCtx m f => m (f [CMD.CommandInfo])
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clusterGetKeysInSlot)  #570 (line in Coconut source)


_coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[CommandInfo]  #578 (line in Coconut source)
command: Returning[_coconut.typing.Sequence[CommandInfo]] = sendRequest(_coconut.Annotated['_coconut.typing.Sequence[CommandInfo]', _coconut_type_expr_5], ["COMMAND",])  #578 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #578 (line in Coconut source)


__all__ = [  #581 (line in Coconut source)
    "inf",  #582 (line in Coconut source)
    "ClusterInfoResponse",  #583 (line in Coconut source)
    "ClusterInfoResponseState",  #584 (line in Coconut source)
    "OK",  #585 (line in Coconut source)
    "Down",  #586 (line in Coconut source)
    "clusterInfo",  #587 (line in Coconut source)
    "clusterMyshardid",  #588 (line in Coconut source)
    "ClusterNodesResponse",  #589 (line in Coconut source)
    "ClusterNodesResponseEntry",  #590 (line in Coconut source)
    "ClusterNodesResponseSlotSpec",  #591 (line in Coconut source)
    "ClusterNodesResponseSingleSlot",  #592 (line in Coconut source)
    "ClusterNodesResponseSlotRange",  #593 (line in Coconut source)
    "ClusterNodesResponseSlotImporting",  #594 (line in Coconut source)
    "ClusterNodesResponseSlotMigrating",  #595 (line in Coconut source)
    "clusterNodes",  #596 (line in Coconut source)
    "ClusterSlotsResponse",  #597 (line in Coconut source)
    "ClusterSlotsResponseEntry",  #598 (line in Coconut source)
    "ClusterSlotsNode",  #599 (line in Coconut source)
    "clusterSlots",  #600 (line in Coconut source)
    "ClusterSlotStatsMetric",  #601 (line in Coconut source)
    "ClusterSlotStatsKeyCount",  #602 (line in Coconut source)
    "ClusterSlotStatsCpuUsec",  #603 (line in Coconut source)
    "ClusterSlotStatsMemoryBytes",  #604 (line in Coconut source)
    "ClusterSlotStatsNetworkBytesIn",  #605 (line in Coconut source)
    "ClusterSlotStatsNetworkBytesOut",  #606 (line in Coconut source)
    "ClusterSlotStatsOrderByOpts",  #607 (line in Coconut source)
    "defaultClusterSlotStatsOrderByOpts",  #608 (line in Coconut source)
    "ClusterSlotStatsQuery",  #609 (line in Coconut source)
    "ClusterSlotStatsSlotsRange",  #610 (line in Coconut source)
    "ClusterSlotStatsOrderBy",  #611 (line in Coconut source)
    "ClusterSlotStatsResponse",  #612 (line in Coconut source)
    "ClusterSlotStatsResponseEntry",  #613 (line in Coconut source)
    "clusterSlotStats",  #614 (line in Coconut source)
    "clusterSlotStatsSlotsRange",  #615 (line in Coconut source)
    "clusterSlotStatsOrderBy",  #616 (line in Coconut source)
    "clusterSlotStatsOrderByOpts",  #617 (line in Coconut source)
    "ClusterMigrationSlotRange",  #618 (line in Coconut source)
    "ClusterMigrationTask",  #619 (line in Coconut source)
    "ClusterMigrationStatusResponse",  #620 (line in Coconut source)
    "clusterMigrationImport",  #621 (line in Coconut source)
    "clusterMigrationCancelId",  #622 (line in Coconut source)
    "clusterMigrationCancelAll",  #623 (line in Coconut source)
    "clusterMigrationStatus",  #624 (line in Coconut source)
    "clusterMigrationStatusAll",  #625 (line in Coconut source)
    "clusterMigrationStatusId",  #626 (line in Coconut source)
    "clusterSetSlotNode",  #627 (line in Coconut source)
    "clusterSetSlotStable",  #628 (line in Coconut source)
    "clusterSetSlotImporting",  #629 (line in Coconut source)
    "clusterSetSlotMigrating",  #630 (line in Coconut source)
    "clusterGetKeysInSlot",  #631 (line in Coconut source)
    "command"]  #632 (line in Coconut source)
