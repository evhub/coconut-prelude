#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c0d4d8d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/Control/Flow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Control.Flow (the network-control package): how much each side of a
connection may still send.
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



from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)


#: defaultMaxStreams :: Int
defaultMaxStreams: int = 64  #10 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #10 (line in Coconut source)
#: defaultMaxStreamData :: Int
defaultMaxStreamData: int = 262144  #12 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #12 (line in Coconut source)
#: defaultMaxData :: Int
defaultMaxData: int = defaultMaxStreamData * defaultMaxStreams  #14 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #14 (line in Coconut source)

#: type WindowSize = Int
if TYPE_CHECKING:  #17 (line in Coconut source)
    WindowSize = _coconut.TypeAliasType("WindowSize", 'int')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    WindowSize = _coconut_type_alias('WindowSize', 'int', _coconut.globals())  #17 (line in Coconut source)



class TxFlow(_coconut.NamedTuple("TxFlow", [("txfSent", 'int'), ("txfLimit", 'int')])):  #20 (line in Coconut source)
    """
    data TxFlow = TxFlow {txfSent :: Int64, txfLimit :: Int64}
    """  #23 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('txfSent', 'txfLimit')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        txfSent: int  #20 (line in Coconut source)
        txfLimit: int  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (txfSent, txfLimit,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('txfSent', 'txfLimit'))  #20 (line in Coconut source)

def newTxFlow(window: int) -> TxFlow:  #26 (line in Coconut source)
    """
    newTxFlow :: Int64 -> TxFlow
    """  #29 (line in Coconut source)
    return TxFlow(0, window)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTxFlow)  #26 (line in Coconut source)


def txWindowSize(flow: TxFlow) -> int:  #33 (line in Coconut source)
    """
    txWindowSize :: TxFlow -> Int64
    -- what may still be sent
    """  #37 (line in Coconut source)
    return flow.txfLimit - flow.txfSent  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(txWindowSize)  #33 (line in Coconut source)


class RxFlow(_coconut.NamedTuple("RxFlow", [("rxfBufSize", 'int'), ("rxfConsumed", 'int'), ("rxfReceived", 'int'), ("rxfLimit", 'int')])):  #41 (line in Coconut source)
    """
    data RxFlow = RxFlow {
        rxfBufSize :: Int64, rxfConsumed :: Int64, rxfReceived :: Int64, rxfLimit :: Int64
    }
    """  #46 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('rxfBufSize', 'rxfConsumed', 'rxfReceived', 'rxfLimit')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        rxfBufSize: int  #41 (line in Coconut source)
        rxfConsumed: int  #41 (line in Coconut source)
        rxfReceived: int  #41 (line in Coconut source)
        rxfLimit: int  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rxfBufSize, rxfConsumed, rxfReceived, rxfLimit,) = _coconut.data_field_getters(4)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rxfBufSize', 'rxfConsumed', 'rxfReceived', 'rxfLimit'))  #41 (line in Coconut source)

def newRxFlow(window: int) -> RxFlow:  #49 (line in Coconut source)
    """
    newRxFlow :: Int64 -> RxFlow
    """  #52 (line in Coconut source)
    return RxFlow(window, 0, 0, window)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newRxFlow)  #49 (line in Coconut source)


def rxWindowSize(flow: RxFlow) -> int:  #56 (line in Coconut source)
    """
    rxWindowSize :: RxFlow -> Int64
    -- what the other side may still send
    """  #60 (line in Coconut source)
    return flow.rxfLimit - flow.rxfReceived  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rxWindowSize)  #56 (line in Coconut source)


class _coconut_union_FlowControlType(_coconut.union_base):  #64 (line in Coconut source)
    """
    data FlowControlType = FCTWindowUpdate | FCTMaxData
    -- whether the other side is told how much more it may send (as HTTP/2
    --  does), or how much it may have sent (as QUIC does)
    """  #69 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FCTWindowUpdate], _coconut.typing.Type[FCTMaxData]], ...]]'  #64 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FlowControlType]]'  #64 (line in Coconut source)
    else:  #64 (line in Coconut source)
        _coconut_union_variants = ('FCTWindowUpdate', 'FCTMaxData')  #64 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FlowControlType = _coconut.class_named(_coconut_py_str('FlowControlType'))(_coconut_union_FlowControlType)  #64 (line in Coconut source)
class FCTWindowUpdate(_coconut_union_FlowControlType, _coconut.collections.namedtuple("FCTWindowUpdate", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class FCTMaxData(_coconut_union_FlowControlType, _coconut.collections.namedtuple("FCTMaxData", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)



if TYPE_CHECKING:  #64 (line in Coconut source)
    FlowControlType: _coconut.typing.TypeAlias = FCTWindowUpdate | FCTMaxData  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _coconut_union_FlowControlType.__union_variants__ = (FCTWindowUpdate, FCTMaxData)  #64 (line in Coconut source)
    _coconut_union_FlowControlType.__union__ = _coconut_union_FlowControlType  #64 (line in Coconut source)
    FlowControlType = _coconut_union_FlowControlType  #64 (line in Coconut source)

def maybeOpenRxWindow(  #74 (line in Coconut source)
    consumed: int,  #75 (line in Coconut source)
    kind: FlowControlType,  #76 (line in Coconut source)
    flow: RxFlow) -> (  #77 (line in Coconut source)
    _coconut.typing.Tuple[RxFlow, Maybe[int]]):  #78 (line in Coconut source)
    """
    maybeOpenRxWindow :: Int64 -> FlowControlType -> RxFlow -> (RxFlow, Maybe Int64)
    -- when something received has been dealt with: what to tell the other
    --  side, once it's at least half of the window
    """  #83 (line in Coconut source)
    _coconut_where_total_0 = flow.rxfConsumed + consumed  #92 (line in Coconut source)
    _coconut_where_limit_0 = _coconut_where_total_0 + flow.rxfBufSize  #93 (line in Coconut source)
    _coconut_where_more_0 = _coconut_where_total_0 + flow.rxfBufSize - flow.rxfLimit  #94 (line in Coconut source)


    return ((  #84 (line in Coconut source)
            flow._replace(rxfConsumed=_coconut_where_total_0, rxfLimit=_coconut_where_limit_0),  #86 (line in Coconut source)
            Just(_coconut_where_more_0 if (_coconut.isinstance)(kind, FCTWindowUpdate) else _coconut_where_limit_0)) if  #87 (line in Coconut source)
        _coconut_where_more_0 >= flow.rxfBufSize // 2  #89 (line in Coconut source)
        else (flow._replace(rxfConsumed=_coconut_where_total_0), nothing))  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeOpenRxWindow)  #74 (line in Coconut source)


def checkRxLimit(received: int, flow: RxFlow) -> (_coconut.typing.Tuple[RxFlow, bool]):  #97 (line in Coconut source)
    """
    checkRxLimit :: Int64 -> RxFlow -> (RxFlow, Bool)
    -- whether something received was within the limit
    """  #101 (line in Coconut source)
    _coconut_where_total_1 = flow.rxfReceived + received  #107 (line in Coconut source)


    return (  #102 (line in Coconut source)
        (flow._replace(rxfReceived=_coconut_where_total_1), True)  #103 (line in Coconut source)
        if _coconut_where_total_1 <= flow.rxfLimit  #104 (line in Coconut source)
        else (flow, False))  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkRxLimit)  #97 (line in Coconut source)


__all__ = [  #110 (line in Coconut source)
    "checkRxLimit",  #111 (line in Coconut source)
    "defaultMaxData",  #112 (line in Coconut source)
    "defaultMaxStreamData",  #113 (line in Coconut source)
    "defaultMaxStreams",  #114 (line in Coconut source)
    "FCTMaxData",  #115 (line in Coconut source)
    "FCTWindowUpdate",  #116 (line in Coconut source)
    "FlowControlType",  #117 (line in Coconut source)
    "maybeOpenRxWindow",  #118 (line in Coconut source)
    "newRxFlow",  #119 (line in Coconut source)
    "newTxFlow",  #120 (line in Coconut source)
    "RxFlow",  #121 (line in Coconut source)
    "rxWindowSize",  #122 (line in Coconut source)
    "TxFlow",  #123 (line in Coconut source)
    "txWindowSize",  #124 (line in Coconut source)
    "WindowSize"]  #125 (line in Coconut source)
