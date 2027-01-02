#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc04db315

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP2/H2/Sender.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.H2.Sender: writes everything that a connection sends.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #10 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #10 (line in Coconut source)
from prelude.Control.Monad.STM import check  #10 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #10 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #10 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #10 (line in Coconut source)
from prelude.Network.HPACK.Table import setLimitForEncoding  #13 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderList  #14 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameData  #15 (line in Coconut source)
from prelude.Network.HTTP2.Frame import FrameHeader  #15 (line in Coconut source)
from prelude.Network.HTTP2.Frame import StreamId  #15 (line in Coconut source)
from prelude.Network.HTTP2.Frame import encodeFrameHeader  #15 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Body  #21 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Context  #21 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Outgoing  #21 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Progress  #21 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import Table  #21 (line in Coconut source)
from prelude.Network.HTTP2.H2.Context import without  #21 (line in Coconut source)
from prelude.Network.HTTP2.H2.Headers import encodeHeaders  #24 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsClosed  #25 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import ConnectionIsTimeout  #25 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import sendAllGivingUp  #25 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import isTimedOut  #30 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import sending  #30 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import stalled  #30 (line in Coconut source)
from prelude.Network.HTTP2.H2.Watchdog import timedOutSTM  #30 (line in Coconut source)


class Piece(_coconut.NamedTuple("Piece", [("streamId", 'StreamId'), ("chunks", '_coconut.typing.Sequence[T.Any]'), ("size", 'int'), ("trailers", '_coconut.typing.Optional[TokenHeaderList]')])):  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    """A frame of DATA."""  #39 (line in Coconut source)


    __slots__ = ()  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    _coconut_is_data = True  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    __match_args__ = ('streamId', 'chunks', 'size', 'trailers')  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    def __eq__(self, other):  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    def __hash__(self):  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    if not TYPE_CHECKING:  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        streamId: StreamId  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        chunks: _coconut.typing.Sequence[T.Any]  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        size: int  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        trailers: _coconut.typing.Optional[TokenHeaderList]  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (streamId, chunks, size, trailers,) = _coconut.data_field_getters(4)  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('streamId', 'chunks', 'size', 'trailers'))  # bytes, or views of them  # at the end of the body  #33 (line in Coconut source)

class Plan(_coconut.NamedTuple("Plan", [("out", 'Outgoing'), ("pieces", '_coconut.typing.Sequence[Piece]'), ("window", 'int'), ("bodies", 'T.Dict[StreamId, Body]')])):  #42 (line in Coconut source)
    """What's sent next, and what that leaves."""  #43 (line in Coconut source)


    #: how much DATA is sent at once
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('out', 'pieces', 'window', 'bodies')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        out: Outgoing  #42 (line in Coconut source)
        pieces: _coconut.typing.Sequence[Piece]  #42 (line in Coconut source)
        window: int  #42 (line in Coconut source)
        bodies: T.Dict[StreamId, Body]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (out, pieces, window, bodies,) = _coconut.data_field_getters(4)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('out', 'pieces', 'window', 'bodies'))  #42 (line in Coconut source)

_BUDGET = 65536  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _split(chunks: _coconut.typing.Sequence[T.Any], size: int) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[T.Any], int]):  #50 (line in Coconut source)
    """As much of some chunks as fits, the rest, and how much that is."""  #51 (line in Coconut source)
    return _coconut_tail_call_of(_splitting)(chunks, size, (), 0)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #50 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def _splitting(  #55 (line in Coconut source)
    chunks: _coconut.typing.Sequence[T.Any],  #56 (line in Coconut source)
    size: int,  #57 (line in Coconut source)
    taken: _coconut.typing.Sequence[T.Any],  #58 (line in Coconut source)
    total: int) -> (  #59 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[T.Any], int]):  #60 (line in Coconut source)
    while True:  #55 (line in Coconut source)
        if not chunks or total >= size:  #61 (line in Coconut source)
            return (taken, chunks, total)  #62 (line in Coconut source)
        chunk, rest = chunks[0], chunks[1:]  #63 (line in Coconut source)
        room = size - total  #64 (line in Coconut source)
        if len(chunk) <= room:  #65 (line in Coconut source)
            try:  #66 (line in Coconut source)
                _coconut_tre_check_0 = _splitting is _coconut_recursive_func_0  #66 (line in Coconut source)
            except _coconut.NameError:  #66 (line in Coconut source)
                _coconut_tre_check_0 = False  #66 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #66 (line in Coconut source)
                (chunks, size, taken, total,) = (rest, size, (*taken, chunk), total + len(chunk),)  #66 (line in Coconut source)
                continue  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                return _coconut_tail_call_of(_splitting)(rest, size, (*taken, chunk), total + len(chunk))  #66 (line in Coconut source)

        view = memoryview(chunk)  #67 (line in Coconut source)
        return ((*taken, view[:room]), (view[room:], *rest), size)  #68 (line in Coconut source)
        return None  #55 (line in Coconut source)


_coconut_recursive_func_0 = _splitting  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_splitting)  #55 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _planned(out: Outgoing) -> Plan:  #71 (line in Coconut source)
    """Everything that can be sent now, a frame at a time from each stream."""  #72 (line in Coconut source)
    last = {fields.streamId for fields in out.fields if fields.isLast}  #73 (line in Coconut source)
    bodies = {sid: body for sid, body in out.bodies.items() if sid not in last}  #74 (line in Coconut source)
    ready = [  #75 (line in Coconut source)
        sid  #76 (line in Coconut source)
        for sid, body in bodies.items()  #77 (line in Coconut source)
        if body.chunks or (isinstance)(body.trailers, Just)]  #78 (line in Coconut source)
    return _coconut_tail_call_of(_planning)(out.maxFrame, ready, _BUDGET, Plan(out, (), out.window, bodies))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_planned)  #71 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _planning(maxFrame: int, ready: _coconut.typing.Sequence[StreamId], budget: int, plan: Plan) -> Plan:  #83 (line in Coconut source)
    while True:  #83 (line in Coconut source)
        if not ready or budget <= 0:  #84 (line in Coconut source)
            return plan  #85 (line in Coconut source)
        sid, others = ready[0], ready[1:]  #86 (line in Coconut source)
        body = plan.bodies[sid]  #87 (line in Coconut source)
        chunks, rest, size = _split(  #88 (line in Coconut source)
            body.chunks, max(0, min(maxFrame, body.window, plan.window, budget)))  #89 (line in Coconut source)
        trailers = body.trailers.x if (isinstance)(body.trailers, Just) and not rest else None  #91 (line in Coconut source)
        if size == 0 and trailers is None:  #92 (line in Coconut source)
            try:  #93 (line in Coconut source)
                _coconut_tre_check_0 = _planning is _coconut_recursive_func_1  #93 (line in Coconut source)
            except _coconut.NameError:  #93 (line in Coconut source)
                _coconut_tre_check_0 = False  #93 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #93 (line in Coconut source)
                (maxFrame, ready, budget, plan,) = (maxFrame, others, budget, plan,)  #93 (line in Coconut source)
                continue  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                return _coconut_tail_call_of(_planning)(maxFrame, others, budget, plan)  #93 (line in Coconut source)

        left = {n: b for n, b in plan.bodies.items() if n != sid}  #94 (line in Coconut source)
        try:  #95 (line in Coconut source)
            _coconut_tre_check_0 = _planning is _coconut_recursive_func_1  #95 (line in Coconut source)
        except _coconut.NameError:  #95 (line in Coconut source)
            _coconut_tre_check_0 = False  #95 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #95 (line in Coconut source)
            (maxFrame, ready, budget, plan,) = (  #95 (line in Coconut source)
                maxFrame,  #96 (line in Coconut source)
                [*others, sid] if rest else others,  #97 (line in Coconut source)
                budget - size,  #98 (line in Coconut source)
                Plan(  #99 (line in Coconut source)
                    plan.out,  #100 (line in Coconut source)
                    (*plan.pieces, Piece(sid, chunks, size, trailers)),  #101 (line in Coconut source)
                    plan.window - size,  #102 (line in Coconut source)
                    # (at the end, so that the others come first the next time)
                    left  #104 (line in Coconut source)
                    if trailers is not None  #105 (line in Coconut source)
                    else {**left, sid: body._replace(window=body.window - size, chunks=rest)}),)  #106 (line in Coconut source)
            continue  #95 (line in Coconut source)
        else:  #95 (line in Coconut source)
            return _coconut_tail_call_of(_planning)(  #95 (line in Coconut source)
                maxFrame,  #96 (line in Coconut source)
                [*others, sid] if rest else others,  #97 (line in Coconut source)
                budget - size,  #98 (line in Coconut source)
                Plan(  #99 (line in Coconut source)
                    plan.out,  #100 (line in Coconut source)
                    (*plan.pieces, Piece(sid, chunks, size, trailers)),  #101 (line in Coconut source)
                    plan.window - size,  #102 (line in Coconut source)
                    left  #104 (line in Coconut source)
                    if trailers is not None  #105 (line in Coconut source)
                    else {**left, sid: body._replace(window=body.window - size, chunks=rest)}))  #106 (line in Coconut source)
        return None  #83 (line in Coconut source)


_coconut_recursive_func_1 = _planning  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_planning)  #83 (line in Coconut source)


def _is_empty(plan: Plan) -> bool:  #111 (line in Coconut source)
    return not (plan.pieces  #112 (line in Coconut source)
        or plan.out.controls  #113 (line in Coconut source)
        or plan.out.fields  #114 (line in Coconut source)
        or (isinstance)(plan.out.encoderLimit, Just))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_empty)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _gave_up(ctx: Context) -> STM[T.Any]:  #119 (line in Coconut source)
    return _coconut_tail_call_of((orElse))(  #122 (line in Coconut source)
        (orElse)(  #121 (line in Coconut source)
        timedOutSTM(ctx.watchdog),  #120 (line in Coconut source)
        readTVar(ctx.abandoned).__bind__(check)),  #121 (line in Coconut source)
        ctx.giveUp)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gave_up)  #119 (line in Coconut source)


@do  #126 (line in Coconut source)
@_coconut_lazy_annotated  #127 (line in Coconut source)
async def _next(ctx: Context, wasStalled: bool) -> STM[Either[bool, Plan]]:  #127 (line in Coconut source)
    """What to send, or else whether it's only windows that are in the way, once that changes."""  #128 (line in Coconut source)
    out = await readTVar(ctx.outgoing)  #129 (line in Coconut source)
    plan = _planned(out)  #130 (line in Coconut source)
    if _is_empty(plan):  #131 (line in Coconut source)
        isStalled = any([bool(body.chunks) for body in out.bodies.values()])  #132 (line in Coconut source)
        await check(out.isDone or isStalled != wasStalled)  #133 (line in Coconut source)
        return STM.__pure__(Left(isStalled))  #134 (line in Coconut source)
    await writeTVar(ctx.outgoing, out._replace(  #135 (line in Coconut source)
        controls=(),  #136 (line in Coconut source)
        fields=(),  #137 (line in Coconut source)
        bodies=frozendict(plan.bodies),  #138 (line in Coconut source)
        window=plan.window,  #139 (line in Coconut source)
        encoderLimit=nothing))  #140 (line in Coconut source)
    table = await readTVar(ctx.table)  #142 (line in Coconut source)
    ended = [  #143 (line in Coconut source)
        *[fields.streamId for fields in out.fields if fields.isLast],  #144 (line in Coconut source)
        *[piece.streamId for piece in plan.pieces if piece.trailers is not None]]  #145 (line in Coconut source)
    await _noted(ctx, table, ended, plan.pieces)  #147 (line in Coconut source)
    return STM.__pure__(Right(plan))  #148 (line in Coconut source)



def _noted(  #151 (line in Coconut source)
    ctx: Context,  #152 (line in Coconut source)
    table: Table,  #153 (line in Coconut source)
    ended: _coconut.typing.Sequence[StreamId],  #154 (line in Coconut source)
    pieces: _coconut.typing.Sequence[Piece]  #155 (line in Coconut source)
    ) -> STM[T.Any]:  #156 (line in Coconut source)
    """Says how far streams have got, and forgets those that are over."""  #157 (line in Coconut source)
    _coconut_where_sizes_0 = (  #165 (line in Coconut source)
        {sid: 0 for sid in ended}  #166 (line in Coconut source)
        | collectby(((lambda _coconut_obj: _coconut_obj.streamId) if TYPE_CHECKING else _coconut.operator.attrgetter("streamId")), pieces, ((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size")), reduce_func=(_coconut.operator.add)))  #167 (line in Coconut source)


    return reduce(  #158 (line in Coconut source)
        lambda before, sid: before.__bind__(  #159 (line in Coconut source)
            lambda _: _noting(ctx, table, sid, _coconut_where_sizes_0[sid], sid in ended)),  #160 (line in Coconut source)
        _coconut_where_sizes_0,  #162 (line in Coconut source)
        STM.__pure__(()))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noted)  #151 (line in Coconut source)


@do  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
async def _noting(  #172 (line in Coconut source)
    ctx: Context,  #173 (line in Coconut source)
    table: Table,  #174 (line in Coconut source)
    sid: StreamId,  #175 (line in Coconut source)
    size: int,  #176 (line in Coconut source)
    isEnded: bool  #177 (line in Coconut source)
    ) -> STM[T.Any]:  #178 (line in Coconut source)
    if sid not in table.streams:  #179 (line in Coconut source)
        return STM.__pure__(())  #180 (line in Coconut source)
    stream = table.streams[sid]  #181 (line in Coconut source)
    await modifyTVar(stream.progress, _coconut_partial(_sent, size, isEnded))  #182 (line in Coconut source)
    if isEnded and not (await readTVar(stream.incoming)).isOpen:  #183 (line in Coconut source)
        await modifyTVar(ctx.table, _coconut_complex_partial(without, {1: sid}, 2, ()))  #184 (line in Coconut source)
    return STM.__pure__(())  #185 (line in Coconut source)



@_coconut_tco  #188 (line in Coconut source)
def _sent(size: int, isEnded: bool, progress: Progress) -> Progress:  #188 (line in Coconut source)
    return _coconut_tail_call_of(progress._replace)(  #188 (line in Coconut source)
        queued=progress.queued - size,  #189 (line in Coconut source)
        end=(  #190 (line in Coconut source)
            Just(Right(()))  #191 (line in Coconut source)
            if isEnded and (isinstance)(progress.end, Nothing)  #192 (line in Coconut source)
            else progress.end))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sent)  #188 (line in Coconut source)


def _encoded(ctx: Context, plan: Plan) -> bytes:  #198 (line in Coconut source)
    out = plan.out  #199 (line in Coconut source)
    if (isinstance)(out.encoderLimit, Just):  #200 (line in Coconut source)
        unIO(setLimitForEncoding(out.encoderLimit.x, ctx.encoder))  #201 (line in Coconut source)
    return b"".join([  #202 (line in Coconut source)
        *out.controls, *[  #203 (line in Coconut source)
            # (in this order, since the encoder's table changes with each)
            encodeHeaders(  #206 (line in Coconut source)
                ctx.encoder,  #207 (line in Coconut source)
                out.maxFrame,  #208 (line in Coconut source)
                fields.streamId if (isinstance)(fields.parent, Nothing) else fields.parent.x,  #209 (line in Coconut source)
                fields.fields,  #210 (line in Coconut source)
                fields.isLast,  #211 (line in Coconut source)
                nothing if (isinstance)(fields.parent, Nothing) else Just(fields.streamId))  #212 (line in Coconut source)
            for fields in out.fields],  #214 (line in Coconut source)
        *flatten([_data(ctx, out.maxFrame, piece) for piece in plan.pieces])])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #198 (line in Coconut source)


def _data(ctx: Context, maxFrame: int, piece: Piece) -> _coconut.typing.Sequence[T.Any]:  #220 (line in Coconut source)
    _coconut_where_isLast_0 = piece.trailers is not None and not piece.trailers  #242 (line in Coconut source)


    return (*((encodeFrameHeader(  #223 (line in Coconut source)
                    FrameData,  #224 (line in Coconut source)
                    FrameHeader(piece.size, 1 if _coconut_where_isLast_0 else 0, piece.streamId)),  #225 (line in Coconut source)
                *piece.chunks) if  #227 (line in Coconut source)
            _coconut_where_isLast_0 or piece.size  #229 (line in Coconut source)
            else ()), *((  #230 (line in Coconut source)
                encodeHeaders(  #234 (line in Coconut source)
                    ctx.encoder, maxFrame, piece.streamId, piece.trailers, True, nothing),)  #235 (line in Coconut source)
            if piece.trailers  #238 (line in Coconut source)
            else ()))  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data)  #220 (line in Coconut source)


def send(ctx: Context) -> _coconut.typing.Optional[BaseException]:  #245 (line in Coconut source)
    """Writes until the connection is over, and says what went wrong, if anything."""  #246 (line in Coconut source)
    result = safe_call(_send, ctx, False)  #247 (line in Coconut source)
    return result.result if result.error is None else result.error  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #245 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _send(ctx: Context, wasStalled: bool) -> _coconut.typing.Optional[BaseException]:  #251 (line in Coconut source)
    while True:  #251 (line in Coconut source)
        _coconut_case_match_to_0 = unIO(atomically(  #252 (line in Coconut source)
            (orElse)(_gave_up(ctx).__fmap__(const(None)), _next(ctx, wasStalled))))  #253 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #255 (line in Coconut source)
        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #255 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #255 (line in Coconut source)
            _coconut_case_match_check_0 = True  #255 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #255 (line in Coconut source)
            return _coconut_tail_call_of(_reason)(ctx)  #256 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #257 (line in Coconut source)
                _coconut_match_set_name_isStalled = _coconut.unmatched  #257 (line in Coconut source)
                isStalled = _coconut.unmatched  #257 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #257 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #257 (line in Coconut source)
                    _coconut_match_set_name_isStalled = _coconut_match_temp_0[0]  #257 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #257 (line in Coconut source)
            if _coconut_case_match_check_0:  #257 (line in Coconut source)
                isStalled = _coconut_match_set_name_isStalled  #257 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #257 (line in Coconut source)
                if unIO(atomically(readTVar(ctx.outgoing))).isDone:  #258 (line in Coconut source)
                    return None  #259 (line in Coconut source)
                stalled(ctx.watchdog, isStalled)  #260 (line in Coconut source)
                try:  #261 (line in Coconut source)
                    _coconut_tre_check_0 = _send is _coconut_recursive_func_2  #261 (line in Coconut source)
                except _coconut.NameError:  #261 (line in Coconut source)
                    _coconut_tre_check_0 = False  #261 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #261 (line in Coconut source)
                    (ctx, wasStalled,) = (ctx, isStalled,)  #261 (line in Coconut source)
                    continue  #261 (line in Coconut source)
                else:  #261 (line in Coconut source)
                    return _coconut_tail_call_of(_send)(ctx, isStalled)  #261 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #262 (line in Coconut source)
                _coconut_match_set_name_plan = _coconut.unmatched  #262 (line in Coconut source)
                plan = _coconut.unmatched  #262 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #262 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #262 (line in Coconut source)
                    _coconut_match_set_name_plan = _coconut_match_temp_1[0]  #262 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #262 (line in Coconut source)
            if _coconut_case_match_check_0:  #262 (line in Coconut source)
                plan = _coconut_match_set_name_plan  #262 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #262 (line in Coconut source)
                if wasStalled:  #263 (line in Coconut source)
                    stalled(ctx.watchdog, False)  #264 (line in Coconut source)
                data = _encoded(ctx, plan)  #265 (line in Coconut source)
                isSent = sending(  #266 (line in Coconut source)
                    ctx.watchdog, lambda: sendAllGivingUp(ctx.config, data, _gave_up(ctx)))  #267 (line in Coconut source)
                if isSent:  #269 (line in Coconut source)
                    return _coconut_tail_call_of(_send)(ctx, False)  #269 (line in Coconut source)
                return _coconut_tail_call_of(_reason)(ctx)  #269 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #252 (line in Coconut source)
                if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #252 (line in Coconut source)
                    _coconut.match_already_handled()  #252 (line in Coconut source)
                else:  #252 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #252 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #252 (line in Coconut source)
        return None  #251 (line in Coconut source)
_coconut_recursive_func_2 = _send  #251 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #251 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _reason(ctx: Context) -> BaseException:  #272 (line in Coconut source)
    if isTimedOut(ctx.watchdog):  #273 (line in Coconut source)
        return _coconut_tail_call_of(ConnectionIsTimeout)()  #273 (line in Coconut source)
    return _coconut_tail_call_of(ConnectionIsClosed)()  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reason)  #272 (line in Coconut source)
