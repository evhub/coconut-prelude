#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x17d6cdde

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../../../../prelude-source/Control/Distributed/Process/ManagedProcess/Server/Priority.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.ManagedProcess.Server.Priority: servers that sort
their messages by how important they are, and check them before handling them.
Run them with pserve.

    from prelude.Control.Distributed.Process.ManagedProcess import (
        PrioritisedProcessDefinition, ProcessDefinition,
    )
    from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import (
        ensure, prioritiseCall_, refuse, setPriority,
    )

    PrioritisedProcessDefinition(
        ProcessDefinition(),
        priorities=[prioritiseCall_(str, s => setPriority(10 if s == "urgent" else 1))],
        filters=[refuse(int, (. < 0)), ensure(total => total < 100)],
    )

From 0 to 100, a higher priority goes first, and among the same ones, whichever
came first. What has no priority comes last.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-5])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)

from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Control.Distributed.Process import Message  #26 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #26 (line in Coconut source)
from prelude.Control.Distributed.Process import UnencodedMessage  #26 (line in Coconut source)
from prelude.Control.Distributed.Process import unwrapMessage  #26 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitOther  #32 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitReason  #32 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import act  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallMessage  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CastMessage  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import currentTimeout  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import dequeue  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import DispatchFilter  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import DispatchPriority  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import enqueue  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import eval  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import evalAfter  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Filter  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import FilterOk  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import FilterReject  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import FilterSafe  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import FilterSkip  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import FilterStop  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import GenProcess  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import peek  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import processDefinition  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import processFilters  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import processQueue  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import processState  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import processUnhandledMsgPolicy  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import push  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import rejectToCaller  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import runAfter  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ServerMessage  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import setProcessState  #33 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import setUserTimeout  #33 (line in Coconut source)
from prelude.typevars import TypeForm  #64 (line in Coconut source)


# Priorities:


def setPriority(n: int) -> int:  #70 (line in Coconut source)
    """
    setPriority :: Int -> Priority m
    -- from 0 to 100
    """  #74 (line in Coconut source)
    return max(0, min(100, n))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setPriority)  #70 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def _sent(kind: T.Any, tp: TypeForm[_coconut_typevar_A_0], msg: Message) -> Maybe[_coconut_typevar_A_0]:  #78 (line in Coconut source)
    """What a client sent, if it's of some type."""  #79 (line in Coconut source)
    return _coconut_tail_call_of(unwrapMessage(kind, msg).__bind__)(  #80 (line in Coconut source)
        lambda sent: unwrapMessage(tp, UnencodedMessage(sent.content)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sent)  #78 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def prioritiseCall(tp: TypeForm[_coconut_typevar_A_1], func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_1], int]) -> DispatchPriority[_coconut_typevar_S_0]:  #85 (line in Coconut source)
    """
    prioritiseCall :: (Serializable a, Serializable b) => (s -> a -> Priority b) -> DispatchPriority s
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(DispatchPriority)(lambda s, msg: _sent(CallMessage, tp, msg).__fmap__(_coconut_partial(func, s)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prioritiseCall)  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def prioritiseCall_(tp: TypeForm[_coconut_typevar_A_2], func: _coconut.typing.Callable[[_coconut_typevar_A_2], int]) -> DispatchPriority[T.Any]:  #92 (line in Coconut source)
    """
    prioritiseCall_ :: (Serializable a, Serializable b) => (a -> Priority b) -> DispatchPriority s
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(prioritiseCall)(tp, lambda _, x: func(x))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prioritiseCall_)  #92 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def prioritiseCast(tp: TypeForm[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_3], int]) -> DispatchPriority[_coconut_typevar_S_1]:  #99 (line in Coconut source)
    """
    prioritiseCast :: Serializable a => (s -> a -> Priority ()) -> DispatchPriority s
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(DispatchPriority)(lambda s, msg: _sent(CastMessage, tp, msg).__fmap__(_coconut_partial(func, s)))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prioritiseCast)  #99 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def prioritiseCast_(tp: TypeForm[_coconut_typevar_A_4], func: _coconut.typing.Callable[[_coconut_typevar_A_4], int]) -> DispatchPriority[T.Any]:  #106 (line in Coconut source)
    """
    prioritiseCast_ :: Serializable a => (a -> Priority ()) -> DispatchPriority s
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(prioritiseCast)(tp, lambda _, x: func(x))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prioritiseCast_)  #106 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #113 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def prioritiseInfo(tp: TypeForm[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_S_2, _coconut_typevar_A_5], int]) -> DispatchPriority[_coconut_typevar_S_2]:  #113 (line in Coconut source)
    """
    prioritiseInfo :: Serializable a => (s -> a -> Priority ()) -> DispatchPriority s
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(DispatchPriority)(lambda s, msg: unwrapMessage(tp, msg).__fmap__(_coconut_partial(func, s)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prioritiseInfo)  #113 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def prioritiseInfo_(tp: TypeForm[_coconut_typevar_A_6], func: _coconut.typing.Callable[[_coconut_typevar_A_6], int]) -> DispatchPriority[T.Any]:  #120 (line in Coconut source)
    """
    prioritiseInfo_ :: Serializable a => (a -> Priority ()) -> DispatchPriority s
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(prioritiseInfo)(tp, lambda _, x: func(x))  #124 (line in Coconut source)


# Filters:


#: data FilterHandler s
#: -- (here, these are filters already)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(prioritiseInfo_)  #120 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #132 (line in Coconut source)
if TYPE_CHECKING:  #132 (line in Coconut source)
    FilterHandler = _coconut.TypeAliasType("FilterHandler", 'DispatchFilter[_coconut_typevar_S_3]', type_params=(_coconut_typevar_S_3,))  # type: _coconut.typing.TypeAlias  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    FilterHandler = _coconut_type_alias('FilterHandler', 'DispatchFilter[_coconut_typevar_S_3]', _coconut.globals(), None, None, (_coconut_typevar_S_3,))  #132 (line in Coconut source)



_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #135 (line in Coconut source)

def check(handler: FilterHandler[_coconut_typevar_S_4]) -> DispatchFilter[_coconut_typevar_S_4]:  #135 (line in Coconut source)
    """
    check :: FilterHandler s -> DispatchFilter s
    """  #138 (line in Coconut source)
    return handler  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #135 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def info(  #142 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #143 (line in Coconut source)
    good: _coconut.typing.Callable[[_coconut_typevar_S_5, _coconut_typevar_A_7], Process[bool]],  #144 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[_coconut_typevar_S_5, _coconut_typevar_A_7], Process[Filter[_coconut_typevar_S_5]]]  #145 (line in Coconut source)
    ) -> DispatchFilter[_coconut_typevar_S_5]:  #146 (line in Coconut source)
    """
    info :: Serializable m => (s -> m -> Process Bool) -> (s -> m -> Process (Filter s)) -> FilterHandler s
    -- what to do with messages for which something isn't True. Those that were
    --  sent as a call or a cast count too, unlike in Haskell
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(DispatchFilter)(lambda s, msg: _checked(good, otherwise, s, _anything(tp, msg)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(info)  #142 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def _anything(tp: TypeForm[_coconut_typevar_A_8], msg: Message) -> Maybe[_coconut_typevar_A_8]:  #155 (line in Coconut source)
    _coconut_where_found_0 = _sent(ServerMessage, tp, msg)  #157 (line in Coconut source)


    if (isinstance)(_coconut_where_found_0, Just):  #156 (line in Coconut source)
        return _coconut_where_found_0  #156 (line in Coconut source)
    return _coconut_tail_call_of(unwrapMessage)(tp, msg)  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_anything)  #155 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _checked(good: T.Any, otherwise: T.Any, state: T.Any, found: Maybe[T.Any]) -> Process[Maybe[Filter[T.Any]]]:  #160 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #167 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #167 (line in Coconut source)
            return Process.resolve(good(state, x)).__bind__(  #167 (line in Coconut source)
                lambda yes: Process.__pure__(FilterOk(state)) if yes else otherwise(state, x)  #168 (line in Coconut source)
                ).__fmap__(Just)  #169 (line in Coconut source)
        return Process.__pure__(nothing)  #170 (line in Coconut source)


else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('4 good, otherwise, state, found', {"good": 'T.Any', "otherwise": 'T.Any', "state": 'T.Any', "found": 'Maybe[T.Any]', "return": 'Process[Maybe[Filter[T.Any]]]'})  #160 (line in Coconut source)
    def _checked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_0:  #167 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("good" not in _coconut_match_kwargs) and ("otherwise" not in _coconut_match_kwargs) and ("state" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                _coconut_match_set_name_good = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_set_name_otherwise = _coconut_match_args[1]  #167 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[2]  #167 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[3]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #167 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_0 = True  #167 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #167 (line in Coconut source)
                        _coconut_match_check_0 = None  #167 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                good = _coconut_match_set_name_good  #167 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #167 (line in Coconut source)
                state = _coconut_match_set_name_state  #167 (line in Coconut source)
                x = _coconut_match_set_name_x  #167 (line in Coconut source)

                return _coconut_tail_call_of(Process.resolve(good(state, x)).__bind__(  #167 (line in Coconut source)
                    lambda yes: Process.__pure__(FilterOk(state)) if yes else otherwise(state, x)  #168 (line in Coconut source)
                    ).__fmap__)(Just)  #169 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            if _coconut_match_args_len == 4:  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(nothing)  #170 (line in Coconut source)



        if not _coconut_match_check_0:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _checked', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #160 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #173 (line in Coconut source)
_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def info_(  #173 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_9],  #174 (line in Coconut source)
    good: _coconut.typing.Callable[[_coconut_typevar_A_9], Process[bool]],  #175 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[_coconut_typevar_S_6, _coconut_typevar_A_9], Process[Filter[_coconut_typevar_S_6]]]  #176 (line in Coconut source)
    ) -> DispatchFilter[_coconut_typevar_S_6]:  #177 (line in Coconut source)
    """
    info_ :: Serializable m => (m -> Process Bool) -> (s -> m -> Process (Filter s)) -> FilterHandler s
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(info)(tp, lambda _, x: good(x), otherwise)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(info_)  #173 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def api(  #184 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10],  #185 (line in Coconut source)
    good: _coconut.typing.Callable[[_coconut_typevar_S_7, _coconut_typevar_A_10], Process[bool]],  #186 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[_coconut_typevar_S_7, ServerMessage], Process[Filter[_coconut_typevar_S_7]]]  #187 (line in Coconut source)
    ) -> DispatchFilter[_coconut_typevar_S_7]:  #188 (line in Coconut source)
    """
    api :: (Serializable m, Serializable b) => (s -> m -> Process Bool) -> (s -> Message m b -> Process (Filter s)) -> FilterHandler s
    -- only what clients sent, with whom to reply to
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(DispatchFilter)(lambda s, msg: _checked(  #193 (line in Coconut source)
        lambda state, sent: good(state, sent.content),  #194 (line in Coconut source)
        otherwise,  #195 (line in Coconut source)
        s,  #196 (line in Coconut source)
        unwrapMessage(ServerMessage, msg).__bind__(  #197 (line in Coconut source)
            lambda sent: unwrapMessage(tp, UnencodedMessage(sent.content)).__fmap__(  #198 (line in Coconut source)
                const(sent)))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(api)  #184 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #212 (line in Coconut source)
def api_(  #205 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11],  #206 (line in Coconut source)
    good: _coconut.typing.Callable[[_coconut_typevar_A_11], Process[bool]],  #207 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[_coconut_typevar_S_8, ServerMessage], Process[Filter[_coconut_typevar_S_8]]]  #208 (line in Coconut source)
    ) -> DispatchFilter[_coconut_typevar_S_8]:  #209 (line in Coconut source)
    """
    api_ :: (Serializable m, Serializable b) => (m -> Process Bool) -> (s -> Message m b -> Process (Filter s)) -> FilterHandler s
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(api)(tp, lambda _, x: good(x), otherwise)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(api_)  #205 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def raw(  #216 (line in Coconut source)
    good: _coconut.typing.Callable[[_coconut_typevar_S_9, Message], Process[bool]],  #217 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[_coconut_typevar_S_9, Message], Process[Maybe[Filter[_coconut_typevar_S_9]]]]  #218 (line in Coconut source)
    ) -> DispatchFilter[_coconut_typevar_S_9]:  #219 (line in Coconut source)
    """
    raw :: (s -> Message -> Process Bool) -> (s -> Message -> Process (Maybe (Filter s))) -> FilterHandler s
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(DispatchFilter)(lambda s, msg: Process.resolve(good(s, msg)).__bind__(  #223 (line in Coconut source)
        lambda yes: Process.__pure__(Just(FilterOk(s))) if yes else otherwise(s, msg)))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw)  #216 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #234 (line in Coconut source)
def raw_(  #228 (line in Coconut source)
    good: _coconut.typing.Callable[[Message], Process[bool]],  #229 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[_coconut_typevar_S_10, Message], Process[Maybe[Filter[_coconut_typevar_S_10]]]]  #230 (line in Coconut source)
    ) -> DispatchFilter[_coconut_typevar_S_10]:  #231 (line in Coconut source)
    """
    raw_ :: (Message -> Process Bool) -> (s -> Message -> Process (Maybe (Filter s))) -> FilterHandler s
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(raw)(lambda _, msg: good(msg), otherwise)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raw_)  #228 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def refuse(tp: TypeForm[_coconut_typevar_A_12], bad: _coconut.typing.Callable[[_coconut_typevar_A_12], bool]) -> DispatchFilter[T.Any]:  #238 (line in Coconut source)
    """
    refuse :: Serializable m => (m -> Bool) -> DispatchFilter s
    -- handles some messages as if nothing were for them. (In Haskell, those
    --  for which it's False)
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(info_)(tp, lambda x: Process.__pure__(not bad(x)), reject("RejectedByServer"))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refuse)  #238 (line in Coconut source)


def reject(reason: T.Any) -> (_coconut.typing.Callable[[T.Any, T.Any], Process[Filter[T.Any]]]):  #247 (line in Coconut source)
    """
    reject :: Show r => r -> s -> m -> Process (Filter s)
    """  #250 (line in Coconut source)
    return lambda state, _: Process.__pure__(FilterReject(str(reason), state))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reject)  #247 (line in Coconut source)


def rejectApi(reason: T.Any) -> (_coconut.typing.Callable[[T.Any, ServerMessage], Process[Filter[T.Any]]]):  #254 (line in Coconut source)
    """
    rejectApi :: (Show r, Serializable m, Serializable b) => r -> s -> Message m b -> Process (Filter s)
    -- and tells the caller why
    """  #258 (line in Coconut source)
    return lambda state, msg: rejectToCaller(msg, str(reason)).__fmap__(const(FilterSkip(state)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rejectApi)  #254 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #262 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def crash(state: _coconut_typevar_S_11, reason: ExitReason) -> Process[Filter[_coconut_typevar_S_11]]:  #262 (line in Coconut source)
    """
    crash :: s -> ExitReason -> Process (Filter s)
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(FilterStop(state, reason))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crash)  #262 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def store(func: _coconut.typing.Callable[[_coconut_typevar_S_12], _coconut_typevar_S_12]) -> DispatchFilter[_coconut_typevar_S_12]:  #269 (line in Coconut source)
    """
    store :: (s -> s) -> DispatchFilter s
    -- changes the state before each message
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(DispatchFilter)(lambda s, _: Process.__pure__(Just(FilterOk(func(s)))))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(store)  #269 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #277 (line in Coconut source)
_coconut_typevar_S_13 = _coconut.typing.TypeVar("_coconut_typevar_S_13", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def storeM(tp: TypeForm[_coconut_typevar_A_13], func: _coconut.typing.Callable[[_coconut_typevar_S_13, _coconut_typevar_A_13], Process[_coconut_typevar_S_13]]) -> DispatchFilter[_coconut_typevar_S_13]:  #277 (line in Coconut source)
    """
    storeM :: Serializable m => (s -> m -> Process s) -> DispatchFilter s
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(info)(tp, lambda _, _x: Process.__pure__(False), lambda s, x: func(s, x).__fmap__(FilterOk))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(storeM)  #277 (line in Coconut source)


_FAILED = ExitOther("FilterFailed")  #284 (line in Coconut source)


_coconut_typevar_S_14 = _coconut.typing.TypeVar("_coconut_typevar_S_14", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def ensure(func: _coconut.typing.Callable[[_coconut_typevar_S_14], bool]) -> DispatchFilter[_coconut_typevar_S_14]:  #287 (line in Coconut source)
    """
    ensure :: (s -> Bool) -> DispatchFilter s
    -- stops the server if its state isn't as it should be
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(DispatchFilter)(lambda s, _: Process.__pure__(  #292 (line in Coconut source)
        Just(FilterOk(s) if func(s) else FilterStop(s, _FAILED))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensure)  #287 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_S_15 = _coconut.typing.TypeVar("_coconut_typevar_S_15", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #300 (line in Coconut source)
def ensureM(tp: TypeForm[_coconut_typevar_A_14], func: _coconut.typing.Callable[[_coconut_typevar_S_15, _coconut_typevar_A_14], Process[bool]]) -> DispatchFilter[_coconut_typevar_S_15]:  #297 (line in Coconut source)
    """
    ensureM :: Serializable m => (s -> m -> Process Bool) -> DispatchFilter s
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(info)(tp, func, lambda s, _: crash(s, _FAILED))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ensureM)  #297 (line in Coconut source)


_coconut_typevar_S_16 = _coconut.typing.TypeVar("_coconut_typevar_S_16", infer_variance=True)  #304 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def safely(func: _coconut.typing.Callable[[_coconut_typevar_S_16, Message], bool]) -> DispatchFilter[_coconut_typevar_S_16]:  #304 (line in Coconut source)
    """
    safely :: (s -> Message -> Bool) -> DispatchFilter s
    -- messages that are still there if their handler is interrupted by an exit
    --  that the server handles
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(DispatchFilter)(lambda s, msg: Process.__pure__(  #310 (line in Coconut source)
        Just(FilterSafe(s) if func(s, msg) else FilterOk(s))))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safely)  #304 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_S_17 = _coconut.typing.TypeVar("_coconut_typevar_S_17", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def safe(tp: TypeForm[_coconut_typevar_A_15], func: _coconut.typing.Callable[[_coconut_typevar_S_17, _coconut_typevar_A_15], bool]) -> DispatchFilter[_coconut_typevar_S_17]:  #315 (line in Coconut source)
    """
    safe :: Serializable m => (s -> m -> Bool) -> DispatchFilter s
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(safely)(lambda s, msg: unwrapMessage(tp, msg).__fmap__(_coconut_partial(func, s)) == Just(True))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe)  #315 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #322 (line in Coconut source)
_coconut_typevar_S_18 = _coconut.typing.TypeVar("_coconut_typevar_S_18", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def apiSafe(tp: TypeForm[_coconut_typevar_A_16], func: _coconut.typing.Callable[[_coconut_typevar_S_18, _coconut_typevar_A_16], bool]) -> DispatchFilter[_coconut_typevar_S_18]:  #322 (line in Coconut source)
    """
    apiSafe :: (Serializable m, Serializable b) => (s -> m -> Maybe b -> Bool) -> DispatchFilter s
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(safely)(lambda s, msg: _sent(ServerMessage, tp, msg).__fmap__(_coconut_partial(func, s)) == Just(True))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apiSafe)  #322 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "act",  #330 (line in Coconut source)
    "currentTimeout",  #331 (line in Coconut source)
    "eval",  #332 (line in Coconut source)
    "evalAfter",  #333 (line in Coconut source)
    "GenProcess",  #334 (line in Coconut source)
    "peek",  #335 (line in Coconut source)
    "dequeue",  #336 (line in Coconut source)
    "processQueue",  #337 (line in Coconut source)
    "processDefinition",  #338 (line in Coconut source)
    "processFilters",  #339 (line in Coconut source)
    "processState",  #340 (line in Coconut source)
    "processUnhandledMsgPolicy",  #341 (line in Coconut source)
    "push",  #342 (line in Coconut source)
    "enqueue",  #343 (line in Coconut source)
    "runAfter",  #344 (line in Coconut source)
    "setProcessState",  #345 (line in Coconut source)
    "setUserTimeout",  #346 (line in Coconut source)
    "setPriority",  #347 (line in Coconut source)
    "prioritiseCall",  #348 (line in Coconut source)
    "prioritiseCall_",  #349 (line in Coconut source)
    "prioritiseCast",  #350 (line in Coconut source)
    "prioritiseCast_",  #351 (line in Coconut source)
    "prioritiseInfo",  #352 (line in Coconut source)
    "prioritiseInfo_",  #353 (line in Coconut source)
    "FilterHandler",  #354 (line in Coconut source)
    "check",  #355 (line in Coconut source)
    "info",  #356 (line in Coconut source)
    "info_",  #357 (line in Coconut source)
    "api",  #358 (line in Coconut source)
    "api_",  #359 (line in Coconut source)
    "raw",  #360 (line in Coconut source)
    "raw_",  #361 (line in Coconut source)
    "refuse",  #362 (line in Coconut source)
    "reject",  #363 (line in Coconut source)
    "rejectApi",  #364 (line in Coconut source)
    "crash",  #365 (line in Coconut source)
    "store",  #366 (line in Coconut source)
    "storeM",  #367 (line in Coconut source)
    "ensure",  #368 (line in Coconut source)
    "ensureM",  #369 (line in Coconut source)
    "safely",  #370 (line in Coconut source)
    "safe",  #371 (line in Coconut source)
    "apiSafe"]  #372 (line in Coconut source)
