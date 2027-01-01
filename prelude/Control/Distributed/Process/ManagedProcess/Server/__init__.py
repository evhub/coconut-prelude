#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf9b5a609

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../../prelude-source/Control/Distributed/Process/ManagedProcess/Server/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.ManagedProcess.Server: what servers do with
messages.

A handler's type comes first, and says which messages it's for. handleCall's
get the server's state and the message, and give a reply and what to do next:
`reply(answer, new_state)`, or `replyWith(answer, action)`. handleCast's, and
the others, only give what to do next: `continue_(new_state)`, `stop(reason)`,
and so on. Those whose names end with an underscore don't get the state: what
they give is a function of it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Distributed.Process import liftIO  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import Message  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import newChan  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import ReceivePort  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import sendChan  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import SendPort  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import UnencodedMessage  #16 (line in Coconut source)
from prelude.Control.Distributed.Process import unwrapMessage  #16 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitReason  #29 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import AnyDelay  #30 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import TimeInterval  #30 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallMessage  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallRef  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallRejected  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CallResponse  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import CastMessage  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ChanMessage  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import Dispatcher  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ExitSignalDispatcher  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ExternDispatcher  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import NoReply  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessAction  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessBecome  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessContinue  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessDefinition  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessHibernate  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessReject  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessReply  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessStop  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessStopping  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ProcessTimeout  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ReplyWith  #31 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Internal import ServerMessage  #31 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #55 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #55 (line in Coconut source)
from prelude.typevars import TypeForm  #56 (line in Coconut source)


# When to handle a message:


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields_Condition(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_M_0], bool]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0]):  #62 (line in Coconut source)
        __match_args__ = ('holds',)  #62 (line in Coconut source)
        def __new__(cls, holds: '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_M_0], bool]'):  #62 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def holds(self) -> '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_M_0], bool]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields_Condition(_coconut.NamedTuple("Condition", [("holds", '_coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_M_0], bool]')]), _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class Condition(_coconut_data_fields_Condition[_coconut_typevar_S_0, _coconut_typevar_M_0], _coconut.typing.Generic[_coconut_typevar_S_0, _coconut_typevar_M_0]):  #62 (line in Coconut source)
    """
    data Condition s m
    """  #65 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('holds',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        holds: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_M_0], bool]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (holds,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('holds',))  #62 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #68 (line in Coconut source)

def condition(func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_M_1], bool]) -> Condition[_coconut_typevar_S_1, _coconut_typevar_M_1]:  #68 (line in Coconut source)
    """
    condition :: (a -> b -> Bool) -> Condition a b
    -- something about the state and the message
    """  #72 (line in Coconut source)
    return Condition(func)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condition)  #68 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #76 (line in Coconut source)

def state(func: _coconut.typing.Callable[[_coconut_typevar_S_2], bool]) -> Condition[_coconut_typevar_S_2, T.Any]:  #76 (line in Coconut source)
    """
    state :: (s -> Bool) -> Condition s m
    """  #79 (line in Coconut source)
    return Condition(lambda s, _: func(s))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #76 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #83 (line in Coconut source)

def input(func: _coconut.typing.Callable[[_coconut_typevar_M_2], bool]) -> Condition[T.Any, _coconut_typevar_M_2]:  #83 (line in Coconut source)
    """
    input :: (m -> Bool) -> Condition s m
    """  #86 (line in Coconut source)
    return Condition(lambda _, x: func(x))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(input)  #83 (line in Coconut source)


_always: Condition[T.Any, T.Any] = Condition(lambda _, _x: True)  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


# What to do next:


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def continue_(state: _coconut_typevar_S_3) -> Process[ProcessAction[_coconut_typevar_S_3]]:  #96 (line in Coconut source)
    """
    continue :: s -> Action s
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ProcessContinue(state))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(continue_)  #96 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def timeoutAfter(delay: AnyDelay, state: _coconut_typevar_S_4) -> Process[ProcessAction[_coconut_typevar_S_4]]:  #103 (line in Coconut source)
    """
    timeoutAfter :: Delay -> s -> Action s
    -- from now on, when there's nothing to do for that long, the server's
    --  timeoutHandler does something
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ProcessTimeout(delay, state))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeoutAfter)  #103 (line in Coconut source)


def timeoutAfter_(delay: AnyDelay) -> T.Any:  #112 (line in Coconut source)
    """
    timeoutAfter_ :: Delay -> (s -> Action s)
    """  #115 (line in Coconut source)
    return _coconut_partial(timeoutAfter, delay)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeoutAfter_)  #112 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def hibernate(interval: TimeInterval, state: _coconut_typevar_S_5) -> Process[ProcessAction[_coconut_typevar_S_5]]:  #119 (line in Coconut source)
    """
    hibernate :: TimeInterval -> s -> Process (ProcessAction s)
    -- does nothing for a while
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ProcessHibernate(interval, state))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hibernate)  #119 (line in Coconut source)


def hibernate_(interval: TimeInterval) -> T.Any:  #127 (line in Coconut source)
    """
    hibernate_ :: TimeInterval -> (s -> Action s)
    """  #130 (line in Coconut source)
    return _coconut_partial(hibernate, interval)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hibernate_)  #127 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def become(definition: ProcessDefinition[_coconut_typevar_S_6], state: _coconut_typevar_S_6) -> Process[ProcessAction[_coconut_typevar_S_6]]:  #134 (line in Coconut source)
    """
    become :: ProcessDefinition s -> s -> Action s
    -- goes on as another server
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ProcessBecome(definition, state))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(become)  #134 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def stop(reason: ExitReason) -> Process[ProcessAction[T.Any]]:  #142 (line in Coconut source)
    """
    stop :: ExitReason -> Action s
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ProcessStop(reason))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stop)  #142 (line in Coconut source)


def stop_(reason: ExitReason) -> T.Any:  #149 (line in Coconut source)
    """
    stop_ :: ExitReason -> (s -> Action s)
    """  #152 (line in Coconut source)
    return lambda _: stop(reason)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stop_)  #149 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def stopWith(state: _coconut_typevar_S_7, reason: ExitReason) -> Process[ProcessAction[_coconut_typevar_S_7]]:  #156 (line in Coconut source)
    """
    stopWith :: s -> ExitReason -> Action s
    -- with another state for the shutdownHandler
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ProcessStopping(state, reason))  #161 (line in Coconut source)


# Replies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopWith)  #156 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #167 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def reply(result: _coconut_typevar_B_0, state: _coconut_typevar_S_8) -> Process[ProcessReply[_coconut_typevar_B_0, _coconut_typevar_S_8]]:  #167 (line in Coconut source)
    """
    reply :: Serializable r => r -> s -> Reply r s
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ReplyWith(result, ProcessContinue(state)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reply)  #167 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #174 (line in Coconut source)
_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def replyWith(result: _coconut_typevar_B_1, action: ProcessAction[_coconut_typevar_S_9]) -> Process[ProcessReply[_coconut_typevar_B_1, _coconut_typevar_S_9]]:  #174 (line in Coconut source)
    """
    replyWith :: Serializable r => r -> ProcessAction s -> Reply r s
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ReplyWith(result, action))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replyWith)  #174 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def noReply(action: ProcessAction[_coconut_typevar_S_10]) -> Process[ProcessReply[T.Any, _coconut_typevar_S_10]]:  #181 (line in Coconut source)
    """
    noReply :: Serializable r => ProcessAction s -> Reply r s
    -- (as when somebody else will, by way of a CallRef)
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(NoReply(action))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noReply)  #181 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def noReply_(state: _coconut_typevar_S_11) -> Process[ProcessReply[T.Any, _coconut_typevar_S_11]]:  #189 (line in Coconut source)
    """
    noReply_ :: Serializable r => s -> Reply r s
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(noReply)(ProcessContinue(state))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noReply_)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def haltNoReply_(reason: ExitReason) -> Process[ProcessReply[T.Any, T.Any]]:  #196 (line in Coconut source)
    """
    haltNoReply_ :: Serializable r => ExitReason -> Reply r s
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(noReply)(ProcessStop(reason))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(haltNoReply_)  #196 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def reject(state: _coconut_typevar_S_12, reason: str) -> Process[ProcessReply[T.Any, _coconut_typevar_S_12]]:  #203 (line in Coconut source)
    """
    reject :: s -> String -> Reply r s
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(ProcessReject(reason, ProcessContinue(state)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reject)  #203 (line in Coconut source)


_coconut_typevar_S_13 = _coconut.typing.TypeVar("_coconut_typevar_S_13", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def rejectWith(state: _coconut_typevar_S_13, reason: T.Any) -> Process[ProcessReply[T.Any, _coconut_typevar_S_13]]:  #210 (line in Coconut source)
    """
    rejectWith :: Show r => s -> r -> Reply m s
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(reject)(state, repr(reason))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rejectWith)  #210 (line in Coconut source)


_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def replyTo(ref: CallRef[_coconut_typevar_B_2], result: _coconut_typevar_B_2) -> Process[T.Any]:  #217 (line in Coconut source)
    """
    replyTo :: Serializable m => CallRef m -> m -> Process ()
    -- to a call that a handler got from handleCallFrom, at any time
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(send)(ref.caller, CallResponse(result, ref.tag))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replyTo)  #217 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def replyChan(port: SendPort[_coconut_typevar_B_3], result: _coconut_typevar_B_3) -> Process[T.Any]:  #225 (line in Coconut source)
    """
    replyChan :: Serializable m => SendPort m -> m -> Process ()
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(sendChan)(port, result)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replyChan)  #225 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _make_reply(ref: CallRef[T.Any], answer: ProcessReply[T.Any, T.Any]) -> Process[T.Any]:  #232 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #232 (line in Coconut source)
            if _coconut.isinstance(answer, _coconut.unhandled_data_type(ReplyWith, 2)[0] or ReplyWith) or _coconut.isinstance(answer, _coconut.unhandled_data_type(ProcessReject, 2)[0] or ProcessReject) or _coconut.isinstance(answer, _coconut.unhandled_data_type(NoReply, 1)[0] or NoReply):  #232 (line in Coconut source)
                pass  #232 (line in Coconut source)
            else:  #232 (line in Coconut source)
                _coconut.match_must_be_total(answer)  #232 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ReplyWith, 'ReplyWith', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ProcessReject, 'ProcessReject', 2)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NoReply, 'NoReply', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        if _coconut.isinstance(answer, ReplyWith):  #234 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(ReplyWith)(answer))[0]  #234 (line in Coconut source)
            _coconut_case_action_0 = _coconut.data_fields_tuple(_coconut.fields_of(ReplyWith)(answer))[1]  #234 (line in Coconut source)
            return replyTo(ref, result).__fmap__(const(_coconut_case_action_0))  #234 (line in Coconut source)
        if _coconut.isinstance(answer, ProcessReject):  #235 (line in Coconut source)
            reason = _coconut.data_fields_tuple(_coconut.fields_of(ProcessReject)(answer))[0]  #235 (line in Coconut source)
            _coconut_case_action_1 = _coconut.data_fields_tuple(_coconut.fields_of(ProcessReject)(answer))[1]  #235 (line in Coconut source)
            return send(  #235 (line in Coconut source)
                ref.caller, CallRejected(reason, ref.tag)  #236 (line in Coconut source)
                ).__fmap__(const(_coconut_case_action_1))  #237 (line in Coconut source)
        if _coconut.isinstance(answer, NoReply):  #238 (line in Coconut source)
            _coconut_case_action_2 = _coconut.data_fields_tuple(_coconut.fields_of(NoReply)(answer))[0]  #238 (line in Coconut source)
            return Process.__pure__(_coconut_case_action_2)  #238 (line in Coconut source)


        # Handlers of what clients send:


        raise _coconut.NotImplementedError  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('2 ref, answer', {"ref": 'CallRef[T.Any]', "answer": 'ProcessReply[T.Any, T.Any]', "return": 'Process[T.Any]'})  #232 (line in Coconut source)
    def _make_reply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        if not _coconut_match_check_0:  #234 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ref" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[0]  #234 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ReplyWith if TYPE_CHECKING or _coconut_type(ReplyWith) is _coconut_type else _coconut_checkable(ReplyWith)):  #234 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ReplyWith, 'ReplyWith', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_1[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_1[1]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_0 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #234 (line in Coconut source)
                        _coconut_match_check_0 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ReplyWith, 'ReplyWith', 2, ())  #234 (line in Coconut source)
            if _coconut_match_check_0:  #234 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #234 (line in Coconut source)
                result = _coconut_match_set_name_result  #234 (line in Coconut source)
                action = _coconut_match_set_name_action  #234 (line in Coconut source)

                return _coconut_tail_call_of(replyTo(ref, result).__fmap__)(const(action))  #234 (line in Coconut source)

        if not _coconut_match_check_0:  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ref" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ProcessReject if TYPE_CHECKING or _coconut_type(ProcessReject) is _coconut_type else _coconut_checkable(ProcessReject)):  #235 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ProcessReject, 'ProcessReject', 2)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_reason = _coconut_match_temp_3[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_3[1]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_0 = True  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #235 (line in Coconut source)
                        _coconut_match_check_0 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ProcessReject, 'ProcessReject', 2, ())  #235 (line in Coconut source)
            if _coconut_match_check_0:  #235 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #235 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #235 (line in Coconut source)
                action = _coconut_match_set_name_action  #235 (line in Coconut source)

                return _coconut_tail_call_of(send(  #235 (line in Coconut source)
                    ref.caller, CallRejected(reason, ref.tag)  #236 (line in Coconut source)
                    ).__fmap__)(const(action))  #237 (line in Coconut source)

        if not _coconut_match_check_0:  #238 (line in Coconut source)
            if _coconut_match_args_len == 2:  #238 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NoReply if TYPE_CHECKING or _coconut_type(NoReply) is _coconut_type else _coconut_checkable(NoReply)):  #238 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, NoReply, 'NoReply', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_5[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_0 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #238 (line in Coconut source)
                        _coconut_match_check_0 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, NoReply, 'NoReply', 1, ())  #238 (line in Coconut source)
            if _coconut_match_check_0:  #238 (line in Coconut source)
                action = _coconut_match_set_name_action  #238 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(action)  #238 (line in Coconut source)






        if not _coconut_match_check_0:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _make_reply', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #232 (line in Coconut source)




if TYPE_CHECKING:  #244 (line in Coconut source)
    _Handle = _coconut.TypeAliasType("_Handle", '_coconut.typing.Callable[[T.Any, T.Any], Process[T.Any]]')  # type: _coconut.typing.TypeAlias  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    _Handle = _coconut_type_alias('_Handle', '_coconut.typing.Callable[[T.Any, T.Any], Process[T.Any]]', _coconut.globals())  #244 (line in Coconut source)



@_coconut_tco  #247 (line in Coconut source)
def _dispatcher(  #247 (line in Coconut source)
    kinds: T.Any,  #248 (line in Coconut source)
    tp: T.Any,  #249 (line in Coconut source)
    cond: Condition[T.Any, T.Any],  #250 (line in Coconut source)
    handle: _Handle  #251 (line in Coconut source)
    ) -> Dispatcher[T.Any]:  #252 (line in Coconut source)
    return _coconut_tail_call_of(Dispatcher)(_coconut_partial(_dispatch, kinds, tp, cond, handle))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dispatcher)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _dispatch(  #255 (line in Coconut source)
    kinds: T.Any,  #256 (line in Coconut source)
    tp: T.Any,  #257 (line in Coconut source)
    cond: Condition[T.Any, T.Any],  #258 (line in Coconut source)
    handle: _Handle,  #259 (line in Coconut source)
    state: T.Any,  #260 (line in Coconut source)
    msg: Message  #261 (line in Coconut source)
    ) -> Maybe[Process[T.Any]]:  #262 (line in Coconut source)
    return _coconut_tail_call_of(unwrapMessage(kinds, msg).__bind__)(  #262 (line in Coconut source)
        lambda sent: unwrapMessage(tp, UnencodedMessage(sent.content)).__bind__(  #263 (line in Coconut source)
            lambda x: Just(handle(state, sent)) if cond.holds(state, x) else nothing))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dispatch)  #255 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_S_14 = _coconut.typing.TypeVar("_coconut_typevar_S_14", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def handleCall(  #269 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #270 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_14, _coconut_typevar_A_0], Process[ProcessReply[_coconut_typevar_B_4, _coconut_typevar_S_14]]]  #271 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_14]:  #272 (line in Coconut source)
    """
    handleCall :: (Serializable a, Serializable b) => CallHandler s a b -> Dispatcher s
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(handleCallIf)(tp, _always, handler)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCall)  #269 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_S_15 = _coconut.typing.TypeVar("_coconut_typevar_S_15", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def handleCallIf(  #279 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #280 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_15, _coconut_typevar_A_1],  #281 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_15, _coconut_typevar_A_1], Process[ProcessReply[_coconut_typevar_B_5, _coconut_typevar_S_15]]]  #282 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_15]:  #283 (line in Coconut source)
    """
    handleCallIf :: (Serializable a, Serializable b) => Condition s a -> CallHandler s a b -> Dispatcher s
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(handleCallFromIf)(tp, cond, lambda _, s, x: handler(s, x))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallIf)  #279 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #290 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def handleCall_(tp: TypeForm[_coconut_typevar_A_2], handler: _coconut.typing.Callable[[_coconut_typevar_A_2], Process[_coconut_typevar_B_6]]) -> Dispatcher[T.Any]:  #290 (line in Coconut source)
    """
    handleCall_ :: (Serializable a, Serializable b) => (a -> Process b) -> Dispatcher s
    -- when it's only about the reply
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(handleCallIf_)(tp, _always, handler)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCall_)  #290 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #305 (line in Coconut source)
def handleCallIf_(  #298 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_3],  #299 (line in Coconut source)
    cond: Condition[T.Any, _coconut_typevar_A_3],  #300 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_3], Process[_coconut_typevar_B_7]]  #301 (line in Coconut source)
    ) -> Dispatcher[T.Any]:  #302 (line in Coconut source)
    """
    handleCallIf_ :: (Serializable a, Serializable b) => Condition s a -> (a -> Process b) -> Dispatcher s
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(handleCallIf)(  #306 (line in Coconut source)
        tp, cond, lambda s, x: Process.resolve(handler(x)).__bind__(_coconut_complex_partial(reply, {1: s}, 2, ())))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallIf_)  #298 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #311 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #311 (line in Coconut source)
_coconut_typevar_S_16 = _coconut.typing.TypeVar("_coconut_typevar_S_16", infer_variance=True)  #311 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def handleCallFrom(  #311 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_4],  #312 (line in Coconut source)
    handler: _coconut.typing.Callable[[CallRef[_coconut_typevar_B_8], _coconut_typevar_S_16, _coconut_typevar_A_4], Process[ProcessReply[_coconut_typevar_B_8, _coconut_typevar_S_16]]]  #313 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_16]:  #314 (line in Coconut source)
    """
    handleCallFrom :: (Serializable a, Serializable b) => DeferredCallHandler s a b -> Dispatcher s
    -- also gets whom to reply to, which it can keep for later
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(handleCallFromIf)(tp, _always, handler)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallFrom)  #311 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #322 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #322 (line in Coconut source)
_coconut_typevar_S_17 = _coconut.typing.TypeVar("_coconut_typevar_S_17", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def handleCallFromIf(  #322 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #323 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_17, _coconut_typevar_A_5],  #324 (line in Coconut source)
    handler: _coconut.typing.Callable[[CallRef[_coconut_typevar_B_9], _coconut_typevar_S_17, _coconut_typevar_A_5], Process[ProcessReply[_coconut_typevar_B_9, _coconut_typevar_S_17]]]  #325 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_17]:  #326 (line in Coconut source)
    """
    handleCallFromIf :: (Serializable a, Serializable b) => Condition s a -> DeferredCallHandler s a b -> Dispatcher s
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(_dispatcher)(CallMessage, tp, cond, lambda s, msg: Process.resolve(  #330 (line in Coconut source)
        handler(msg.ref, s, msg.content)  #331 (line in Coconut source)
        ).__bind__(_coconut_partial(_make_reply, msg.ref)))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallFromIf)  #322 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def handleCallFrom_(  #335 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_6],  #336 (line in Coconut source)
    handler: _coconut.typing.Callable[[CallRef[_coconut_typevar_B_10], _coconut_typevar_A_6], Process[ProcessReply[_coconut_typevar_B_10, T.Any]]]  #337 (line in Coconut source)
    ) -> Dispatcher[T.Any]:  #338 (line in Coconut source)
    """
    handleCallFrom_ :: (Serializable a, Serializable b) => StatelessCallHandler s a b -> Dispatcher s
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(handleCallFromIf_)(tp, _always, handler)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallFrom_)  #335 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #345 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def handleCallFromIf_(  #345 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_7],  #346 (line in Coconut source)
    cond: Condition[T.Any, _coconut_typevar_A_7],  #347 (line in Coconut source)
    handler: _coconut.typing.Callable[[CallRef[_coconut_typevar_B_11], _coconut_typevar_A_7], Process[ProcessReply[_coconut_typevar_B_11, T.Any]]]  #348 (line in Coconut source)
    ) -> Dispatcher[T.Any]:  #349 (line in Coconut source)
    """
    handleCallFromIf_ :: (Serializable a, Serializable b) => Condition s a -> StatelessCallHandler s a b -> Dispatcher s
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(handleCallFromIf)(tp, cond, lambda ref, _, x: handler(ref, x))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallFromIf_)  #345 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #356 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #356 (line in Coconut source)
_coconut_typevar_S_18 = _coconut.typing.TypeVar("_coconut_typevar_S_18", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #363 (line in Coconut source)
def handleRpcChan(  #356 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_8],  #357 (line in Coconut source)
    handler: _coconut.typing.Callable[[SendPort[_coconut_typevar_B_12], _coconut_typevar_S_18, _coconut_typevar_A_8], Process[ProcessAction[_coconut_typevar_S_18]]]  #358 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_18]:  #359 (line in Coconut source)
    """
    handleRpcChan :: (Serializable a, Serializable b) => ChannelHandler s a b -> Dispatcher s
    -- for callChan's, which can get many replies
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(handleRpcChanIf)(tp, _always, handler)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleRpcChan)  #356 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_S_19 = _coconut.typing.TypeVar("_coconut_typevar_S_19", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def handleRpcChanIf(  #367 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_9],  #368 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_19, _coconut_typevar_A_9],  #369 (line in Coconut source)
    handler: _coconut.typing.Callable[[SendPort[_coconut_typevar_B_13], _coconut_typevar_S_19, _coconut_typevar_A_9], Process[ProcessAction[_coconut_typevar_S_19]]]  #370 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_19]:  #371 (line in Coconut source)
    """
    handleRpcChanIf :: (Serializable a, Serializable b) => Condition s a -> ChannelHandler s a b -> Dispatcher s
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_dispatcher)(  #375 (line in Coconut source)
        ChanMessage, tp, cond, lambda s, msg: handler(msg.port, s, msg.content))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleRpcChanIf)  #367 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #380 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #380 (line in Coconut source)
_coconut_typevar_S_20 = _coconut.typing.TypeVar("_coconut_typevar_S_20", infer_variance=True)  #380 (line in Coconut source)

@_coconut_tco  #386 (line in Coconut source)
def handleRpcChan_(  #380 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10],  #381 (line in Coconut source)
    handler: _coconut.typing.Callable[[SendPort[_coconut_typevar_B_14], _coconut_typevar_A_10], (_coconut.typing.Callable[[_coconut_typevar_S_20], Process[ProcessAction[_coconut_typevar_S_20]]])]  #382 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_20]:  #383 (line in Coconut source)
    """
    handleRpcChan_ :: (Serializable a, Serializable b) => StatelessChannelHandler s a b -> Dispatcher s
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(handleRpcChanIf_)(tp, _always, handler)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleRpcChan_)  #380 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #390 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #390 (line in Coconut source)
_coconut_typevar_S_21 = _coconut.typing.TypeVar("_coconut_typevar_S_21", infer_variance=True)  #390 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def handleRpcChanIf_(  #390 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11],  #391 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_21, _coconut_typevar_A_11],  #392 (line in Coconut source)
    handler: _coconut.typing.Callable[[SendPort[_coconut_typevar_B_15], _coconut_typevar_A_11], (_coconut.typing.Callable[[_coconut_typevar_S_21], Process[ProcessAction[_coconut_typevar_S_21]]])]  #393 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_21]:  #394 (line in Coconut source)
    """
    handleRpcChanIf_ :: (Serializable a, Serializable b) => Condition s a -> StatelessChannelHandler s a b -> Dispatcher s
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(handleRpcChanIf)(tp, cond, lambda port, s, x: handler(T.cast(T.Any, port), x)(s))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleRpcChanIf_)  #390 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_S_22 = _coconut.typing.TypeVar("_coconut_typevar_S_22", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #407 (line in Coconut source)
def handleCast(  #401 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12],  #402 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_22, _coconut_typevar_A_12], Process[ProcessAction[_coconut_typevar_S_22]]]  #403 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_22]:  #404 (line in Coconut source)
    """
    handleCast :: Serializable a => CastHandler s a -> Dispatcher s
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(handleCastIf)(tp, _always, handler)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCast)  #401 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_S_23 = _coconut.typing.TypeVar("_coconut_typevar_S_23", infer_variance=True)  #411 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def handleCastIf(  #411 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13],  #412 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_23, _coconut_typevar_A_13],  #413 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_23, _coconut_typevar_A_13], Process[ProcessAction[_coconut_typevar_S_23]]]  #414 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_23]:  #415 (line in Coconut source)
    """
    handleCastIf :: Serializable a => Condition s a -> CastHandler s a -> Dispatcher s
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(_dispatcher)(CastMessage, tp, cond, lambda s, msg: handler(s, msg.content))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCastIf)  #411 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #422 (line in Coconut source)
_coconut_typevar_S_24 = _coconut.typing.TypeVar("_coconut_typevar_S_24", infer_variance=True)  #422 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def handleCast_(  #422 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_14],  #423 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_14], (_coconut.typing.Callable[[_coconut_typevar_S_24], Process[ProcessAction[_coconut_typevar_S_24]]])]  #424 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_24]:  #425 (line in Coconut source)
    """
    handleCast_ :: Serializable a => StatelessHandler s a -> Dispatcher s
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(handleCastIf_)(tp, _always, handler)  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCast_)  #422 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #432 (line in Coconut source)
_coconut_typevar_S_25 = _coconut.typing.TypeVar("_coconut_typevar_S_25", infer_variance=True)  #432 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def handleCastIf_(  #432 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_15],  #433 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_25, _coconut_typevar_A_15],  #434 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_15], (_coconut.typing.Callable[[_coconut_typevar_S_25], Process[ProcessAction[_coconut_typevar_S_25]]])]  #435 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_25]:  #436 (line in Coconut source)
    """
    handleCastIf_ :: Serializable a => Condition s a -> StatelessHandler s a -> Dispatcher s
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(handleCastIf)(tp, cond, lambda s, x: handler(x)(s))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCastIf_)  #432 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #443 (line in Coconut source)
_coconut_typevar_S_26 = _coconut.typing.TypeVar("_coconut_typevar_S_26", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #450 (line in Coconut source)
def action(  #443 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_16],  #444 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_16], (_coconut.typing.Callable[[_coconut_typevar_S_26], Process[ProcessAction[_coconut_typevar_S_26]]])]  #445 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_26]:  #446 (line in Coconut source)
    """
    action :: Serializable a => StatelessHandler s a -> Dispatcher s
    -- however it was sent. A call gets no reply
    """  #450 (line in Coconut source)
    return _coconut_tail_call_of(handleDispatch)(tp, lambda s, x: handler(x)(s))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(action)  #443 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #454 (line in Coconut source)
_coconut_typevar_S_27 = _coconut.typing.TypeVar("_coconut_typevar_S_27", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #460 (line in Coconut source)
def handleDispatch(  #454 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_17],  #455 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_27, _coconut_typevar_A_17], Process[ProcessAction[_coconut_typevar_S_27]]]  #456 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_27]:  #457 (line in Coconut source)
    """
    handleDispatch :: Serializable a => ActionHandler s a -> Dispatcher s
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(handleDispatchIf)(tp, _always, handler)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleDispatch)  #454 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #464 (line in Coconut source)
_coconut_typevar_S_28 = _coconut.typing.TypeVar("_coconut_typevar_S_28", infer_variance=True)  #464 (line in Coconut source)

@_coconut_tco  #471 (line in Coconut source)
def handleDispatchIf(  #464 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_18],  #465 (line in Coconut source)
    cond: Condition[_coconut_typevar_S_28, _coconut_typevar_A_18],  #466 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_28, _coconut_typevar_A_18], Process[ProcessAction[_coconut_typevar_S_28]]]  #467 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_28]:  #468 (line in Coconut source)
    """
    handleDispatchIf :: Serializable a => Condition s a -> ActionHandler s a -> Dispatcher s
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(_dispatcher)(ServerMessage, tp, cond, lambda s, msg: handler(s, msg.content))  #472 (line in Coconut source)


# Handlers of anything else:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleDispatchIf)  #464 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #478 (line in Coconut source)
_coconut_typevar_S_29 = _coconut.typing.TypeVar("_coconut_typevar_S_29", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #485 (line in Coconut source)
def handleInfo(  #478 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_19],  #479 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_29, _coconut_typevar_A_19], Process[ProcessAction[_coconut_typevar_S_29]]]  #480 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_29]:  #481 (line in Coconut source)
    """
    handleInfo :: Serializable a => ActionHandler s a -> DeferredDispatcher s
    -- for messages that weren't sent as a call or a cast
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(Dispatcher)(lambda s, msg: unwrapMessage(tp, msg).__fmap__(_coconut_partial(handler, s)))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleInfo)  #478 (line in Coconut source)


_coconut_typevar_S_30 = _coconut.typing.TypeVar("_coconut_typevar_S_30", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def handleRaw(  #489 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_30, Message], Process[ProcessAction[_coconut_typevar_S_30]]]  #490 (line in Coconut source)
    ) -> Dispatcher[_coconut_typevar_S_30]:  #491 (line in Coconut source)
    """
    handleRaw :: ActionHandler s Message -> DeferredDispatcher s
    -- for any message
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(Dispatcher)(lambda s, msg: Just(handler(s, msg)))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleRaw)  #489 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #499 (line in Coconut source)
_coconut_typevar_S_31 = _coconut.typing.TypeVar("_coconut_typevar_S_31", infer_variance=True)  #499 (line in Coconut source)

@_coconut_tco  #506 (line in Coconut source)
def handleExternal(  #499 (line in Coconut source)
    source: STM[_coconut_typevar_A_20],  #500 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_31, _coconut_typevar_A_20], Process[ProcessAction[_coconut_typevar_S_31]]]  #501 (line in Coconut source)
    ) -> ExternDispatcher[_coconut_typevar_S_31]:  #502 (line in Coconut source)
    """
    handleExternal :: Serializable a => STM a -> ActionHandler s a -> ExternDispatcher s
    -- for what STM has
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(ExternDispatcher)(source, handler)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleExternal)  #499 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #510 (line in Coconut source)
_coconut_typevar_S_32 = _coconut.typing.TypeVar("_coconut_typevar_S_32", infer_variance=True)  #510 (line in Coconut source)

@_coconut_tco  #516 (line in Coconut source)
def handleExternal_(  #510 (line in Coconut source)
    source: STM[_coconut_typevar_A_21],  #511 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_21], (_coconut.typing.Callable[[_coconut_typevar_S_32], Process[ProcessAction[_coconut_typevar_S_32]]])]  #512 (line in Coconut source)
    ) -> ExternDispatcher[_coconut_typevar_S_32]:  #513 (line in Coconut source)
    """
    handleExternal_ :: Serializable a => STM a -> StatelessHandler s a -> ExternDispatcher s
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(handleExternal)(source, lambda s, x: handler(x)(s))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleExternal_)  #510 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #520 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #520 (line in Coconut source)
_coconut_typevar_S_33 = _coconut.typing.TypeVar("_coconut_typevar_S_33", infer_variance=True)  #520 (line in Coconut source)

@_coconut_tco  #528 (line in Coconut source)
def handleCallExternal(  #520 (line in Coconut source)
    source: STM[_coconut_typevar_A_22],  #521 (line in Coconut source)
    answer: _coconut.typing.Callable[[_coconut_typevar_B_16], STM[T.Any]],  #522 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_33, _coconut_typevar_A_22], Process[ProcessReply[_coconut_typevar_B_16, _coconut_typevar_S_33]]]  #523 (line in Coconut source)
    ) -> ExternDispatcher[_coconut_typevar_S_33]:  #524 (line in Coconut source)
    """
    handleCallExternal :: Serializable r => STM r -> (w -> STM ()) -> CallHandler s r w -> ExternDispatcher s
    -- for callSTM's
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(ExternDispatcher)(  #529 (line in Coconut source)
        source, lambda s, x: Process.resolve(handler(s, x)).__bind__(_coconut_partial(_answer, answer)))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleCallExternal)  #520 (line in Coconut source)


if TYPE_CHECKING:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def _answer(answer: _coconut.typing.Callable[[T.Any], STM[T.Any]], result: ProcessReply[T.Any, T.Any]) -> Process[T.Any]:  #534 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, ReplyWith, 'ReplyWith', 2)  # type: _coconut_matched_fields  #539 (line in Coconut source)
        if _coconut.isinstance(result, ReplyWith):  #539 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(ReplyWith)(result))[0]  #539 (line in Coconut source)
            action = _coconut.data_fields_tuple(_coconut.fields_of(ReplyWith)(result))[1]  #539 (line in Coconut source)
            return (liftIO(atomically(answer(x))).__fmap__(const(action)))  #540 (line in Coconut source)
        other = result  #542 (line in Coconut source)
        return Process.__pure__(other.action)  #542 (line in Coconut source)


else:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    @_coconut_match_params('2 answer, result', {"answer": '_coconut.typing.Callable[[T.Any], STM[T.Any]]', "result": 'ProcessReply[T.Any, T.Any]', "return": 'Process[T.Any]'})  #534 (line in Coconut source)
    def _answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #534 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #534 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #534 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #534 (line in Coconut source)
        if not _coconut_match_check_1:  #539 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("answer" not in _coconut_match_kwargs):  #539 (line in Coconut source)
                _coconut_match_set_name_answer = _coconut_match_args[0]  #539 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #539 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ReplyWith if TYPE_CHECKING or _coconut_type(ReplyWith) is _coconut_type else _coconut_checkable(ReplyWith)):  #539 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ReplyWith, 'ReplyWith', 2)  # type: _coconut_matched_fields  #539 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #539 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #539 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_7[1]  #539 (line in Coconut source)
                        if not _coconut_match_kwargs:  #539 (line in Coconut source)
                            _coconut_match_check_1 = True  #539 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #539 (line in Coconut source)
                        _coconut_match_check_1 = None  #539 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, ReplyWith, 'ReplyWith', 2, ())  #539 (line in Coconut source)
            if _coconut_match_check_1:  #539 (line in Coconut source)
                answer = _coconut_match_set_name_answer  #539 (line in Coconut source)
                x = _coconut_match_set_name_x  #539 (line in Coconut source)
                action = _coconut_match_set_name_action  #539 (line in Coconut source)

                return _coconut_tail_call_of(liftIO(atomically(answer(x))).__fmap__)(const(action))  #540 (line in Coconut source)

        if not _coconut_match_check_1:  #542 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #542 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #542 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_8  #542 (line in Coconut source)
                if not _coconut_match_kwargs:  #542 (line in Coconut source)
                    _coconut_match_check_1 = True  #542 (line in Coconut source)
            if _coconut_match_check_1:  #542 (line in Coconut source)
                other = _coconut_match_set_name_other  #542 (line in Coconut source)

                return _coconut_tail_call_of(Process.__pure__)(other.action)  #542 (line in Coconut source)



        if not _coconut_match_check_1:  #534 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _answer', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #534 (line in Coconut source)




_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #545 (line in Coconut source)
if TYPE_CHECKING:  #545 (line in Coconut source)
    class _coconut_data_fields_ControlChannel(_coconut.typing.Tuple['(_coconut.typing.Tuple[SendPort[ServerMessage], ReceivePort[ServerMessage]])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_23]):  #545 (line in Coconut source)
        __match_args__ = ('unControl',)  #545 (line in Coconut source)
        def __new__(cls, unControl: '(_coconut.typing.Tuple[SendPort[ServerMessage], ReceivePort[ServerMessage]])') -> 'ControlChannel[_coconut.typing.Any]':  #545 (line in Coconut source)
            raise _coconut.NotImplementedError()  #545 (line in Coconut source)
        @_coconut.property  #545 (line in Coconut source)
        def unControl(self) -> '(_coconut.typing.Tuple[SendPort[ServerMessage], ReceivePort[ServerMessage]])':  #545 (line in Coconut source)
            raise _coconut.NotImplementedError()  #545 (line in Coconut source)
else:  #545 (line in Coconut source)
    class _coconut_data_fields_ControlChannel(_coconut.NamedTuple("ControlChannel", [("unControl", '(_coconut.typing.Tuple[SendPort[ServerMessage], ReceivePort[ServerMessage]])')]), _coconut.typing.Generic[_coconut_typevar_A_23]):  #545 (line in Coconut source)
        __slots__ = ()  #545 (line in Coconut source)
class ControlChannel(_coconut_data_fields_ControlChannel[_coconut_typevar_A_23], _coconut.typing.Generic[_coconut_typevar_A_23]):  #545 (line in Coconut source)
    """
    newtype ControlChannel m
    -- a way to tell a server something that not everybody has
    """  #549 (line in Coconut source)


    __slots__ = ()  #545 (line in Coconut source)
    _coconut_is_data = True  #545 (line in Coconut source)
    __match_args__ = ('unControl',)  #545 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #545 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #545 (line in Coconut source)
    def __eq__(self, other):  #545 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #545 (line in Coconut source)
    def __hash__(self):  #545 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #545 (line in Coconut source)
    if not TYPE_CHECKING:  #545 (line in Coconut source)
        unControl: (_coconut.typing.Tuple[SendPort[ServerMessage], ReceivePort[ServerMessage]])  #545 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #545 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #545 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #545 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #545 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #545 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #545 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unControl,) = _coconut.data_field_getters(1)  #545 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #545 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unControl',))  #545 (line in Coconut source)

_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #552 (line in Coconut source)
if TYPE_CHECKING:  #552 (line in Coconut source)
    class _coconut_data_fields_ControlPort(_coconut.typing.Tuple['SendPort[ServerMessage]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_24]):  #552 (line in Coconut source)
        __match_args__ = ('unPort',)  #552 (line in Coconut source)
        def __new__(cls, unPort: 'SendPort[ServerMessage]') -> 'ControlPort[_coconut.typing.Any]':  #552 (line in Coconut source)
            raise _coconut.NotImplementedError()  #552 (line in Coconut source)
        @_coconut.property  #552 (line in Coconut source)
        def unPort(self) -> 'SendPort[ServerMessage]':  #552 (line in Coconut source)
            raise _coconut.NotImplementedError()  #552 (line in Coconut source)
else:  #552 (line in Coconut source)
    class _coconut_data_fields_ControlPort(_coconut.NamedTuple("ControlPort", [("unPort", 'SendPort[ServerMessage]')]), _coconut.typing.Generic[_coconut_typevar_A_24]):  #552 (line in Coconut source)
        __slots__ = ()  #552 (line in Coconut source)
class ControlPort(_coconut_data_fields_ControlPort[_coconut_typevar_A_24], _coconut.typing.Generic[_coconut_typevar_A_24]):  #552 (line in Coconut source)
    """
    newtype ControlPort m
    -- the end of it that can be sent to others
    """  #556 (line in Coconut source)


    __slots__ = ()  #552 (line in Coconut source)
    _coconut_is_data = True  #552 (line in Coconut source)
    __match_args__ = ('unPort',)  #552 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #552 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #552 (line in Coconut source)
    def __eq__(self, other):  #552 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #552 (line in Coconut source)
    def __hash__(self):  #552 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #552 (line in Coconut source)
    if not TYPE_CHECKING:  #552 (line in Coconut source)
        unPort: SendPort[ServerMessage]  #552 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #552 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #552 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #552 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #552 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #552 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #552 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unPort,) = _coconut.data_field_getters(1)  #552 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #552 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unPort',))  #552 (line in Coconut source)

_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #559 (line in Coconut source)

@_coconut_tco  #562 (line in Coconut source)
def newControlChan(tp: TypeForm[_coconut_typevar_A_25]) -> Process[ControlChannel[_coconut_typevar_A_25]]:  #559 (line in Coconut source)
    """
    newControlChan :: Serializable m => Process (ControlChannel m)
    """  #562 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and ServerMessage  #563 (line in Coconut source)
    return _coconut_tail_call_of(newChan(_coconut.Annotated['ServerMessage', _coconut_type_expr_0]).__fmap__)(ControlChannel)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newControlChan)  #559 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #566 (line in Coconut source)

def channelControlPort(channel: ControlChannel[_coconut_typevar_A_26]) -> ControlPort[_coconut_typevar_A_26]:  #566 (line in Coconut source)
    """
    channelControlPort :: ControlChannel m -> ControlPort m
    """  #569 (line in Coconut source)
    return ControlPort(channel.unControl[0])  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(channelControlPort)  #566 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #573 (line in Coconut source)
_coconut_typevar_S_34 = _coconut.typing.TypeVar("_coconut_typevar_S_34", infer_variance=True)  #573 (line in Coconut source)

@_coconut_tco  #579 (line in Coconut source)
def handleControlChan(  #573 (line in Coconut source)
    channel: ControlChannel[_coconut_typevar_A_27],  #574 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_S_34, _coconut_typevar_A_27], Process[ProcessAction[_coconut_typevar_S_34]]]  #575 (line in Coconut source)
    ) -> ExternDispatcher[_coconut_typevar_S_34]:  #576 (line in Coconut source)
    """
    handleControlChan :: Serializable a => ControlChannel a -> ActionHandler s a -> ExternDispatcher s
    """  #579 (line in Coconut source)
    return _coconut_tail_call_of(handleExternal)(channel.unControl[1].receiveSTM, lambda s, msg: handler(s, msg.content))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleControlChan)  #573 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #583 (line in Coconut source)
_coconut_typevar_S_35 = _coconut.typing.TypeVar("_coconut_typevar_S_35", infer_variance=True)  #583 (line in Coconut source)

@_coconut_tco  #589 (line in Coconut source)
def handleControlChan_(  #583 (line in Coconut source)
    channel: ControlChannel[_coconut_typevar_A_28],  #584 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_A_28], (_coconut.typing.Callable[[_coconut_typevar_S_35], Process[ProcessAction[_coconut_typevar_S_35]]])]  #585 (line in Coconut source)
    ) -> ExternDispatcher[_coconut_typevar_S_35]:  #586 (line in Coconut source)
    """
    handleControlChan_ :: Serializable a => ControlChannel a -> StatelessHandler s a -> ExternDispatcher s
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(handleControlChan)(channel, lambda s, x: handler(x)(s))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleControlChan_)  #583 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #593 (line in Coconut source)
_coconut_typevar_S_36 = _coconut.typing.TypeVar("_coconut_typevar_S_36", infer_variance=True)  #593 (line in Coconut source)

@_coconut_tco  #600 (line in Coconut source)
def handleExit(  #593 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_29],  #594 (line in Coconut source)
    handler: _coconut.typing.Callable[[ProcessId, _coconut_typevar_S_36, _coconut_typevar_A_29], Process[ProcessAction[_coconut_typevar_S_36]]]  #595 (line in Coconut source)
    ) -> ExitSignalDispatcher[_coconut_typevar_S_36]:  #596 (line in Coconut source)
    """
    handleExit :: Serializable a => (ProcessId -> ActionHandler s a) -> ExitSignalDispatcher s
    -- for when somebody asks the server to exit, for some type of reason
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(handleExitIf)(tp, lambda _, _x: True, handler)  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleExit)  #593 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #604 (line in Coconut source)
_coconut_typevar_S_37 = _coconut.typing.TypeVar("_coconut_typevar_S_37", infer_variance=True)  #604 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def handleExitIf(  #604 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_30],  #605 (line in Coconut source)
    cond: _coconut.typing.Callable[[_coconut_typevar_S_37, _coconut_typevar_A_30], bool],  #606 (line in Coconut source)
    handler: _coconut.typing.Callable[[ProcessId, _coconut_typevar_S_37, _coconut_typevar_A_30], Process[ProcessAction[_coconut_typevar_S_37]]]  #607 (line in Coconut source)
    ) -> ExitSignalDispatcher[_coconut_typevar_S_37]:  #608 (line in Coconut source)
    """
    handleExitIf :: Serializable a => (s -> a -> Bool) -> (ProcessId -> ActionHandler s a) -> ExitSignalDispatcher s
    """  #611 (line in Coconut source)
    return _coconut_tail_call_of(ExitSignalDispatcher)(lambda s, pid, msg: unwrapMessage(tp, msg).__bind__(  #612 (line in Coconut source)
        lambda x: Just(handler(pid, s, x)) if cond(s, x) else nothing))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleExitIf)  #604 (line in Coconut source)


__all__ = [  #617 (line in Coconut source)
    "Condition",  #618 (line in Coconut source)
    "condition",  #619 (line in Coconut source)
    "state",  #620 (line in Coconut source)
    "input",  #621 (line in Coconut source)
    "continue_",  #622 (line in Coconut source)
    "timeoutAfter",  #623 (line in Coconut source)
    "timeoutAfter_",  #624 (line in Coconut source)
    "hibernate",  #625 (line in Coconut source)
    "hibernate_",  #626 (line in Coconut source)
    "become",  #627 (line in Coconut source)
    "stop",  #628 (line in Coconut source)
    "stop_",  #629 (line in Coconut source)
    "stopWith",  #630 (line in Coconut source)
    "reply",  #631 (line in Coconut source)
    "replyWith",  #632 (line in Coconut source)
    "noReply",  #633 (line in Coconut source)
    "noReply_",  #634 (line in Coconut source)
    "haltNoReply_",  #635 (line in Coconut source)
    "reject",  #636 (line in Coconut source)
    "rejectWith",  #637 (line in Coconut source)
    "replyTo",  #638 (line in Coconut source)
    "replyChan",  #639 (line in Coconut source)
    "handleCall",  #640 (line in Coconut source)
    "handleCallIf",  #641 (line in Coconut source)
    "handleCall_",  #642 (line in Coconut source)
    "handleCallIf_",  #643 (line in Coconut source)
    "handleCallFrom",  #644 (line in Coconut source)
    "handleCallFromIf",  #645 (line in Coconut source)
    "handleCallFrom_",  #646 (line in Coconut source)
    "handleCallFromIf_",  #647 (line in Coconut source)
    "handleRpcChan",  #648 (line in Coconut source)
    "handleRpcChanIf",  #649 (line in Coconut source)
    "handleRpcChan_",  #650 (line in Coconut source)
    "handleRpcChanIf_",  #651 (line in Coconut source)
    "handleCast",  #652 (line in Coconut source)
    "handleCastIf",  #653 (line in Coconut source)
    "handleCast_",  #654 (line in Coconut source)
    "handleCastIf_",  #655 (line in Coconut source)
    "action",  #656 (line in Coconut source)
    "handleDispatch",  #657 (line in Coconut source)
    "handleDispatchIf",  #658 (line in Coconut source)
    "handleInfo",  #659 (line in Coconut source)
    "handleRaw",  #660 (line in Coconut source)
    "handleExternal",  #661 (line in Coconut source)
    "handleExternal_",  #662 (line in Coconut source)
    "handleCallExternal",  #663 (line in Coconut source)
    "ControlChannel",  #664 (line in Coconut source)
    "ControlPort",  #665 (line in Coconut source)
    "newControlChan",  #666 (line in Coconut source)
    "channelControlPort",  #667 (line in Coconut source)
    "handleControlChan",  #668 (line in Coconut source)
    "handleControlChan_",  #669 (line in Coconut source)
    "handleExit",  #670 (line in Coconut source)
    "handleExitIf"]  #671 (line in Coconut source)
